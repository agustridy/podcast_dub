# Python AI Voice Clone untuk Dubbing Podcast Multibahasa

## 🎙️ Deskripsi Aplikasi

Aplikasi Python ini menggunakan teknologi AI terbaru untuk secara otomatis men-dubbing podcast ke berbagai bahasa sambil mempertahankan suara asli speaker. Sistem ini menggabungkan OpenAI Whisper API untuk transkripsi, GPT untuk terjemahan, dan ElevenLabs API untuk voice cloning. 

[![Tonton di YouTube](https://img.youtube.com/vi/dkzxhlLpI6Y/0.jpg)](https://www.youtube.com/watch?v=dkzxhlLpI6Y)

**Kasus Penggunaan Utama:** Content creator yang ingin melakukan ekspansi ke pasar internasional tanpa harus merekam ulang konten mereka.

## ✨ Fitur Utama

### 1. Voice Cloning Technology
- Clone suara speaker asli menggunakan ElevenLabs API
- Pertahankan karakteristik unik suara speaker
- Support multi-speaker detection

### 2. Multi-Language Support (16 Bahasa)
- 🇺🇸 English
- 🇪🇸 Spanish
- 🇫🇷 French
- 🇩🇪 German
- 🇮🇹 Italian
- 🇵🇹 Portuguese
- 🇵🇱 Polish
- 🇹🇷 Turkish
- 🇷🇺 Russian
- 🇳🇱 Dutch
- 🇨🇿 Czech
- 🇸🇦 Arabic
- 🇨🇳 Chinese
- 🇯🇵 Japanese
- 🇮🇳 Hindi
- 🇰🇷 Korean

### 3. Workflow Otomatis Lengkap
- Transkripsi audio dengan timestamp
- Terjemahan kontekstual menggunakan GPT
- Voice cloning dari sample audio
- Text-to-speech synthesis dengan voice clone
- Export segment audio dengan metadata

## 🛠️ Tech Stack
- **Python 3.8+**
- **OpenAI API** (Whisper untuk transkripsi, GPT untuk terjemahan)
- **ElevenLabs API** (Voice cloning dan text-to-speech)
- **Requests** (HTTP client)
- **Python-dotenv** (Environment variables management)
- **Dataclasses** (Struktur data yang rapi)

## 📦 Instalasi

### 1. Clone Repository
```bash
git clone https://github.com/[your-username]/podcast-dubbing-ai.git
cd podcast-dubbing-ai
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Setup API Keys
Buat file `.env` di root folder dengan konten:
```env
ELEVENLABS_API_KEY=your_elevenlabs_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
```

### 4. Dapatkan API Keys
- **OpenAI API Key**: Dapatkan dari [platform.openai.com](https://platform.openai.com/)
- **ElevenLabs API Key**: Dapatkan dari [elevenlabs.io](https://elevenlabs.io/)

## 🚀 Cara Penggunaan

### 1. Menjalankan Aplikasi
```bash
python podcast_dubbing.py
```

### 2. Workflow Demo
Aplikasi akan menampilkan:
- Banner aplikasi
- Daftar 16 bahasa yang didukung
- Demo workflow dengan podcast sample

### 3. Membuat Project Dubbing Baru
```python
from podcast_dubbing import PodcastDubbingEngine

# Inisialisasi engine
engine = PodcastDubbingEngine(
    elevenlabs_api_key="your_key",
    openai_api_key="your_key"
)

# Buat project dubbing
project = engine.create_dubbing_project(
    audio_path="podcast_episode.mp3",
    source_lang="id",  # Bahasa sumber (Indonesian)
    target_langs=["en", "fr", "ja"]  # Bahasa target
)

# Proses dubbing
engine.process_dubbing(project)
```

### 4. Struktur Output
```
dubbing_projects/
└── proj_1234567890/
    ├── project.json
    ├── en/
    │   ├── segment_000.mp3
    │   ├── segment_001.mp3
    │   └── metadata.json
    ├── fr/
    └── ja/
```

## 📁 Struktur Kode

```
podcast_dubbing.py
├── Data Models
│   ├── TranscriptSegment
│   └── DubbingProject
├── PodcastDubbingEngine Class
│   ├── transcribe_audio()
│   ├── translate_text()
│   ├── create_voice_clone()
│   ├── synthesize_speech()
│   ├── create_dubbing_project()
│   └── process_dubbing()
└── CLI Interface
    ├── print_banner()
    ├── display_supported_languages()
    └── main()
```

## 🔧 Konfigurasi Lanjutan

### Voice Settings
```python
voice_settings = {
    "stability": 0.5,        # Stabilitas suara (0-1)
    "similarity_boost": 0.75, # Similarity dengan suara asli
    "style": 0.0,            # Style ekspresi
    "use_speaker_boost": True # Optimasi untuk speaker
}
```

### Model Configuration
- **Whisper Model**: `whisper-1`
- **Translation Model**: `gpt-4o-mini`
- **TTS Model**: `eleven_multilingual_v2`

## 📊 Monitoring dan Logging

Aplikasi menyediakan logging detail untuk setiap step:
```
🎤 Transcribing audio: podcast_episode.mp3
✅ Transcription complete: 15 segments

🎙️ Creating voice clone: Voice_proj_1234567890
✅ Voice clone created: abc123def456

🌍 Processing: English
📍 Segment 1/15
   Original: Halo dan selamat datang di podcast kami...
   Translated: Hello and welcome to our podcast...
   ✅ Audio generated: segment_000.mp3
```

## 🎯 Contoh Penggunaan Nyata

### Untuk Content Creator
```python
# Dubbing podcast ke 5 bahasa utama
target_languages = ["en", "es", "fr", "de", "ja"]
project = engine.create_dubbing_project(
    audio_path="weekly_podcast.mp3",
    source_lang="id",
    target_langs=target_languages
)
```

### Untuk Agency Production
```python
# Batch processing multiple episodes
episodes = ["ep1.mp3", "ep2.mp3", "ep3.mp3"]
for episode in episodes:
    project = engine.create_dubbing_project(
        audio_path=episode,
        source_lang="id",
        target_langs=["en", "zh", "ko"]
    )
    engine.process_dubbing(project)
```

## 🔄 Integrasi dengan Tools Lain

### 1. FFmpeg untuk Audio Processing
```bash
# Merge semua segment menjadi satu file
ffmpeg -f concat -safe 0 -i segments.txt -c copy output.mp3
```

### 2. Platform Podcast
- Spotify for Podcasters
- Apple Podcasts
- Google Podcasts
- Anchor.fm

### 3. Cloud Storage
- AWS S3
- Google Cloud Storage
- Azure Blob Storage

## 🐛 Troubleshooting

### Error: API Key Invalid
```
❌ Transcription error: Invalid API key
```
**Solusi:** Periksa file `.env` dan pastikan API keys valid.

### Error: Audio File Not Found
```
❌ File not found: podcast_episode.mp3
```
**Solusi:** Pastikan path file audio benar.

### Error: Network Connection
```
⚠️ TTS error: Connection timeout
```
**Solusi:** Periksa koneksi internet dan coba lagi.

## 📈 Performance Optimization

### 1. Batch Processing
```python
# Process multiple segments secara parallel
from concurrent.futures import ThreadPoolExecutor

def process_segment_batch(segments):
    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = []
        for segment in segments:
            future = executor.submit(process_single_segment, segment)
            futures.append(future)
        
        results = [f.result() for f in futures]
    return results
```

### 2. Caching
```python
# Cache hasil transkripsi
import pickle

def get_cached_transcript(audio_path):
    cache_file = f"{audio_path}.cache"
    if os.path.exists(cache_file):
        with open(cache_file, "rb") as f:
            return pickle.load(f)
    return None
```

## Support Me
[![Buy Me a Coffee](https://img.buymeacoffee.com/button-api/?text=Buy%20me%20a%20coffee&emoji=&slug=agustridy&button_colour=FFDD00&font_colour=000000&font_family=Arial&outline_colour=000000&coffee_colour=ffffff)](https://www.buymeacoffee.com/agustridy)

## 📄 Lisensi
Distributed under MIT License. See `LICENSE` for more information.

## 🙏 Terima Kasih