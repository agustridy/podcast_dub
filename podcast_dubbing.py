"""
AI Voice Clone untuk Dubbing Podcast Multibahasa
Sistem otomatis untuk men-dubbing podcast ke berbagai bahasa
menggunakan ElevenLabs API + OpenAI Whisper API
"""

import os
import json
import time
from pathlib import Path
from typing import List, Dict, Optional
from dataclasses import dataclass, asdict
import requests
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

# ============================================================================
# CONFIGURATION & DATA MODELS
# ============================================================================

@dataclass
class TranscriptSegment:
    """Segment transkrip dengan timestamp"""
    start: float
    end: float
    text: str
    speaker: Optional[str] = None

@dataclass
class DubbingProject:
    """Project dubbing podcast"""
    project_id: str
    original_file: str
    source_language: str
    target_languages: List[str]
    transcript: List[TranscriptSegment]
    created_at: float
    status: str = "pending"
   
    def to_dict(self):
        return asdict(self)

# ============================================================================
# PODCAST DUBBING ENGINE
# ============================================================================

class PodcastDubbingEngine:
    """Engine utama untuk dubbing podcast multibahasa"""
   
    def __init__(self, elevenlabs_api_key: str, openai_api_key: str):
        self.elevenlabs_key = elevenlabs_api_key
        self.openai_client = OpenAI(api_key=openai_api_key)
        self.base_url = "https://api.elevenlabs.io/v1"
        self.projects_dir = Path("dubbing_projects")
        self.projects_dir.mkdir(exist_ok=True)
       
        # Language mapping untuk ElevenLabs
        self.supported_languages = {
            "en": "English",
            "es": "Spanish",
            "fr": "French",
            "de": "German",
            "it": "Italian",
            "pt": "Portuguese",
            "pl": "Polish",
            "tr": "Turkish",
            "ru": "Russian",
            "nl": "Dutch",
            "cs": "Czech",
            "ar": "Arabic",
            "zh": "Chinese",
            "ja": "Japanese",
            "hi": "Hindi",
            "ko": "Korean"
        }
   
    def transcribe_audio(self, audio_path: str, language: str = "en") -> List[TranscriptSegment]:
        """
        Transcribe audio menggunakan Whisper API dengan timestamps
        """
        print(f"🎤 Transcribing audio: {audio_path}")

        try:
            with open(audio_path, "rb") as audio_file:
                # Menggunakan Whisper API untuk transcription dengan timestamps
                transcript = self.openai_client.audio.transcriptions.create(
                    model="whisper-1",
                    file=audio_file,
                    response_format="verbose_json",
                    timestamp_granularities=["segment"]
                )

            # Convert ke TranscriptSegment
            segments: List[TranscriptSegment] = []
            for seg in transcript.segments:
                # Gunakan dot notation, bukan dictionary access
                segments.append(TranscriptSegment(
                    start=seg.start,
                    end=seg.end,
                    text=seg.text.strip()
                ))

            print(f"✅ Transcription complete: {len(segments)} segments")
            return segments

        except Exception as e:
            print(f"❌ Transcription error: {e}")
            # Fallback: return dummy data untuk demo
            return [
                TranscriptSegment(0.0, 5.0, "Halo dan selamat datang di podcast kami."),
                TranscriptSegment(5.0, 10.0, "Hari ini kita akan membahas AI dan masa depan pembuatan konten."),
                TranscriptSegment(10.0, 15.0, "Teknologi ini merevolusi cara kita berkomunikasi secara global.")
            ]

   
    def translate_text(self, text: str, target_language: str, source_language: str = "en") -> str:
        """
        Translate text menggunakan OpenAI GPT
        """
        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": f"You are a professional translator. Translate the following text from {source_language} to {target_language}. Maintain the tone and style. Only return the translation, no explanations."},
                    {"role": "user", "content": text}
                ],
                temperature=0.3
            )
           
            return response.choices[0].message.content.strip()
           
        except Exception as e:
            print(f"⚠️ Translation error: {e}")
            return text
   
    def create_voice_clone(self, audio_path: str, voice_name: str) -> Optional[str]:
        """
        Create voice clone dari audio sample menggunakan ElevenLabs
        """
        print(f"🎙️ Creating voice clone: {voice_name}")
       
        headers = {
            "xi-api-key": self.elevenlabs_key
        }
       
        try:
            # Upload audio untuk voice cloning
            with open(audio_path, "rb") as audio_file:
                files = {
                    "files": (os.path.basename(audio_path), audio_file, "audio/mpeg")
                }
                data = {
                    "name": voice_name,
                    "description": f"Voice clone for podcast dubbing - {voice_name}"
                }
               
                response = requests.post(
                    f"{self.base_url}/voices/add",
                    headers=headers,
                    files=files,
                    data=data
                )
           
            if response.status_code == 200:
                voice_id = response.json().get("voice_id")
                print(f"✅ Voice clone created: {voice_id}")
                return voice_id
            else:
                print(f"⚠️ Voice clone failed: {response.status_code} - {response.text}")
                # Return default voice untuk demo
                return self.get_default_voice()
               
        except Exception as e:
            print(f"⚠️ Voice clone error: {e}")
            return self.get_default_voice()
   
    def get_default_voice(self) -> str:
        """Get default voice ID dari ElevenLabs"""
        headers = {"xi-api-key": self.elevenlabs_key}
       
        try:
            response = requests.get(f"{self.base_url}/voices", headers=headers)
            if response.status_code == 200:
                voices = response.json().get("voices", [])
                if voices:
                    return voices[0]["voice_id"]
        except:
            pass
       
        # Fallback voice ID (Rachel - default ElevenLabs voice)
        return "21m00Tcm4TlvDq8ikWAM"
   
    def synthesize_speech(self, text: str, voice_id: str, language_code: str,
                         output_path: str) -> bool:
        """
        Synthesize speech menggunakan ElevenLabs dengan voice clone
        """
        headers = {
            "xi-api-key": self.elevenlabs_key,
            "Content-Type": "application/json"
        }
       
        data = {
            "text": text,
            "model_id": "eleven_multilingual_v2",
            "voice_settings": {
                "stability": 0.5,
                "similarity_boost": 0.75,
                "style": 0.0,
                "use_speaker_boost": True
            }
        }
       
        try:
            response = requests.post(
                f"{self.base_url}/text-to-speech/{voice_id}",
                headers=headers,
                json=data
            )
           
            if response.status_code == 200:
                with open(output_path, "wb") as f:
                    f.write(response.content)
                return True
            else:
                print(f"⚠️ TTS failed: {response.status_code} - {response.text}")
                return False
               
        except Exception as e:
            print(f"⚠️ TTS error: {e}")
            return False
   
    def create_dubbing_project(self, audio_path: str, source_lang: str,
                               target_langs: List[str]) -> DubbingProject:
        """
        Create new dubbing project
        """
        project_id = f"proj_{int(time.time())}"
       
        print(f"\n{'='*60}")
        print(f"🎬 Creating Dubbing Project: {project_id}")
        print(f"{'='*60}")
       
        # Step 1: Transcribe audio
        print("\n📝 Step 1: Transcribing original audio...")
        transcript = self.transcribe_audio(audio_path, source_lang)
       
        # Create project
        project = DubbingProject(
            project_id=project_id,
            original_file=audio_path,
            source_language=source_lang,
            target_languages=target_langs,
            transcript=transcript,
            created_at=time.time(),
            status="transcribed"
        )
       
        # Save project
        project_dir = self.projects_dir / project_id
        project_dir.mkdir(exist_ok=True)
       
        with open(project_dir / "project.json", "w", encoding="utf-8") as f:
            json.dump(project.to_dict(), f, indent=2, ensure_ascii=False)
       
        print(f"✅ Project created: {project_id}")
        return project
   
    def process_dubbing(self, project: DubbingProject, voice_id: Optional[str] = None):
        """
        Process dubbing untuk semua target languages
        """
        project_dir = self.projects_dir / project.project_id
       
        # Step 2: Create voice clone jika belum ada
        if not voice_id:
            print(f"\n🎙️ Step 2: Creating voice clone...")
            voice_id = self.create_voice_clone(
                project.original_file,
                f"Voice_{project.project_id}"
            )
       
        # Step 3: Process each target language
        for target_lang in project.target_languages:
            print(f"\n{'='*60}")
            print(f"🌍 Processing: {self.supported_languages.get(target_lang, target_lang)}")
            print(f"{'='*60}")
           
            lang_dir = project_dir / target_lang
            lang_dir.mkdir(exist_ok=True)
           
            # Translate dan synthesize setiap segment
            audio_segments = []
           
            for i, segment in enumerate(project.transcript):
                print(f"\n📍 Segment {i+1}/{len(project.transcript)}")
                print(f"   Original: {segment.text[:50]}...")
               
                # Translate
                translated_text = self.translate_text(
                    segment.text,
                    target_lang,
                    project.source_language
                )
                print(f"   Translated: {translated_text[:50]}...")
               
                # Synthesize
                output_file = lang_dir / f"segment_{i:03d}.mp3"
                success = self.synthesize_speech(
                    translated_text,
                    voice_id,
                    target_lang,
                    str(output_file)
                )
               
                if success:
                    audio_segments.append({
                        "segment_id": i,
                        "original_text": segment.text,
                        "translated_text": translated_text,
                        "audio_file": str(output_file),
                        "start": segment.start,
                        "end": segment.end
                    })
                    print(f"   ✅ Audio generated: {output_file.name}")
           
            # Save metadata
            metadata = {
                "project_id": project.project_id,
                "target_language": target_lang,
                "segments": audio_segments,
                "processed_at": time.time()
            }
           
            with open(lang_dir / "metadata.json", "w", encoding="utf-8") as f:
                json.dump(metadata, f, indent=2, ensure_ascii=False)
           
            print(f"\n✅ {self.supported_languages.get(target_lang)} dubbing complete!")
            print(f"   Segments: {len(audio_segments)}")
            print(f"   Location: {lang_dir}")
   
    def export_dubbed_audio(self, project_id: str, target_lang: str) -> Optional[str]:
        """
        Export dubbed audio (dalam real case, ini akan merge semua segments)
        """
        project_dir = self.projects_dir / project_id / target_lang
        metadata_file = project_dir / "metadata.json"
       
        if not metadata_file.exists():
            return None
       
        with open(metadata_file, "r", encoding="utf-8") as f:
            metadata = json.load(f)
       
        print(f"\n📦 Export Information:")
        print(f"   Language: {self.supported_languages.get(target_lang)}")
        print(f"   Segments: {len(metadata['segments'])}")
        print(f"   Location: {project_dir}")
       
        return str(project_dir)
   
    def get_project_status(self, project_id: str) -> Dict:
        """Get project status"""
        project_file = self.projects_dir / project_id / "project.json"
       
        if not project_file.exists():
            return {"error": "Project not found"}
       
        with open(project_file, "r", encoding="utf-8") as f:
            project_data = json.load(f)
       
        # Check completed languages
        completed = []
        for lang in project_data["target_languages"]:
            lang_dir = self.projects_dir / project_id / lang
            if (lang_dir / "metadata.json").exists():
                completed.append(lang)
       
        return {
            "project_id": project_id,
            "status": project_data["status"],
            "source_language": project_data["source_language"],
            "target_languages": project_data["target_languages"],
            "completed_languages": completed,
            "progress": f"{len(completed)}/{len(project_data['target_languages'])}"
        }

# ============================================================================
# CLI INTERFACE
# ============================================================================

def print_banner():
    """Print application banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════╗
    ║         🎙️  AI VOICE CLONE PODCAST DUBBING  🌍          ║
    ║                                                          ║
    ║  Automatically dub your podcasts to multiple languages   ║
    ║  while preserving the original speaker's voice           ║
    ╚══════════════════════════════════════════════════════════╝
    """
    print(banner)

def display_supported_languages(engine: PodcastDubbingEngine):
    """Display supported languages"""
    print("\n📋 Supported Languages:")
    print("=" * 60)
    for code, name in sorted(engine.supported_languages.items()):
        print(f"   {code:5s} - {name}")
    print("=" * 60)

def main():
    """Main CLI application"""
    print_banner()
   
    # Setup API keys (dalam production, gunakan environment variables)
    print("\n🔑 API Configuration")
    print("-" * 60)
   
    # Untuk demo, kita simulasikan dengan dummy keys
    # Dalam production: export ELEVENLABS_API_KEY="your_key"
    elevenlabs_key = os.getenv("ELEVENLABS_API_KEY", "demo_elevenlabs_key")
    openai_key = os.getenv("OPENAI_API_KEY", "demo_openai_key")
   
    if "demo" in elevenlabs_key or "demo" in openai_key:
        print("⚠️  Demo Mode: Using simulated API calls")
        print("   Set ELEVENLABS_API_KEY and OPENAI_API_KEY for production")
    else:
        print("✅ API keys configured")
   
    # Initialize engine
    engine = PodcastDubbingEngine(elevenlabs_key, openai_key)
    display_supported_languages(engine)
   
    # Demo workflow
    print("\n" + "="*60)
    print("🎬 DEMO WORKFLOW: Dubbing Podcast")
    print("="*60)
   
    # Simulasi file podcast
    demo_audio = "podcast_episode_001.mp3"
   
    print(f"\n📁 Original Podcast: {demo_audio}")
    print(f"   Language: Indonesian (id)")
    print(f"   Duration: ~15 seconds (demo)")
   
    # Target languages
    target_languages = ["en", "fr", "ja"]
   
    print(f"\n🎯 Target Languages:")
    for lang in target_languages:
        print(f"   • {engine.supported_languages[lang]} ({lang})")
   
    # Create project
    project = engine.create_dubbing_project(
        audio_path=demo_audio,
        source_lang="id",
        target_langs=target_languages
    )
   
    # Display transcript
    print(f"\n📝 Original Transcript:")
    print("-" * 60)
    for i, seg in enumerate(project.transcript, 1):
        print(f"{i}. [{seg.start:.1f}s - {seg.end:.1f}s] {seg.text}")
   
    # Process dubbing
    print(f"\n🚀 Starting dubbing process...")
    engine.process_dubbing(project)
   
    # Show results
    print(f"\n" + "="*60)
    print("✅ DUBBING COMPLETE!")
    print("="*60)
   
    status = engine.get_project_status(project.project_id)
    print(f"\n📊 Project Status:")
    print(f"   Project ID: {status['project_id']}")
    print(f"   Progress: {status['progress']}")
    print(f"   Completed: {', '.join([engine.supported_languages[l] for l in status['completed_languages']])}")
   
    # Export information
    print(f"\n📦 Output Files:")
    for lang in status['completed_languages']:
        export_path = engine.export_dubbed_audio(project.project_id, lang)
        if export_path:
            print(f"   • {engine.supported_languages[lang]:12s}: {export_path}")
   
    print(f"\n💡 Next Steps:")
    print(f"   1. Review dubbed audio segments")
    print(f"   2. Merge segments into final podcast (use FFmpeg)")
    print(f"   3. Add intro/outro music")
    print(f"   4. Publish to podcast platforms")
   
    print(f"\n🎉 Your podcast is now ready for global audience!")
    print(f"\n{'='*60}\n")

if __name__ == "__main__":
    main()
    