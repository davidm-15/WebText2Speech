# WebText2Speech

![WebText2Speech Screenshot](appview.png)

A simple, high-quality text-to-speech web application powered by [Kokoro TTS](https://github.com/nazdridoy/kokoro-tts).

## Features

- 🎙️ **47 voices** - American, British, Spanish, French, Hindi, Italian, Japanese, Portuguese, and Chinese
- ⚡ **Fast synthesis** - ONNX-based inference for quick audio generation
- 📝 **Unlimited text length** - Automatic chunking for long texts
- 🎚️ **Speed control** - Adjust speech speed from 0.5x to 2.0x
- 🌐 **Web UI** - Beautiful, responsive interface
- 🔧 **Headless mode** - Use via command line with curl

## Installation

### 1. Create conda environment
```bash
conda create -n text2speech python=3.11 -y
conda activate text2speech
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Download model files
```bash
wget https://github.com/nazdridoy/kokoro-tts/releases/download/v1.0.0/voices-v1.0.bin
wget https://github.com/nazdridoy/kokoro-tts/releases/download/v1.0.0/kokoro-v1.0.onnx
```

## Usage

### Start the server
```bash
conda activate text2speech
python app.py
```

Server runs at http://localhost:8000

### Stop the server
Press `Ctrl+C` in the terminal, or:
```bash
pkill -f "python app.py"
```

---

## Headless / Command Line Usage

You can use the API directly with `curl` without opening the web UI.

### Basic synthesis
```bash
curl -X POST http://localhost:8000/synthesize \
  -F "text=Hello, this is a test." \
  -F "voice=af_sarah" \
  -F "speed=1.0" \
  --output speech.wav
```

### With different voice and speed
```bash
curl -X POST http://localhost:8000/synthesize \
  -F "text=Welcome to WebText2Speech!" \
  -F "voice=bm_george" \
  -F "speed=0.8" \
  --output speech.wav
```

### From a text file
```bash
curl -X POST http://localhost:8000/synthesize \
  -F "text=$(cat myfile.txt)" \
  -F "voice=af_bella" \
  --output speech.wav
```

### Play audio directly (requires sox)
```bash
curl -X POST http://localhost:8000/synthesize \
  -F "text=This plays immediately" \
  -F "voice=af_sarah" \
  --output - | play -
```

### List available voices
```bash
curl http://localhost:8000/voices
```

### Health check
```bash
curl http://localhost:8000/health
```

---

## Available Voices

| Category | Voices |
|----------|--------|
| **American Female** | af_alloy, af_aoede, af_bella, af_heart, af_jessica, af_kore, af_nicole, af_nova, af_river, af_sarah, af_sky |
| **American Male** | am_adam, am_echo, am_eric, am_fenrir, am_liam, am_michael, am_onyx, am_puck, am_santa |
| **British Female** | bf_alice, bf_emma, bf_isabella, bf_lily |
| **British Male** | bm_daniel, bm_fable, bm_george, bm_lewis |
| **Spanish** | ef_dora, em_alex, em_santa |
| **French** | ff_siwis |
| **Hindi** | hf_alpha, hf_beta, hm_omega, hm_psi |
| **Italian** | if_sara, im_nicola |
| **Japanese** | jf_alpha, jf_gongitsune, jf_nezumi, jf_tebukuro, jm_kumo |
| **Portuguese** | pf_dora, pm_alex, pm_santa |
| **Chinese** | zf_xiaobei |

## API Reference

### POST /synthesize

Convert text to speech.

**Parameters (form-data):**
| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| text | string | required | Text to convert to speech |
| voice | string | af_sarah | Voice ID (see table above) |
| speed | float | 1.0 | Speech speed (0.5 - 2.0) |

**Response:** WAV audio file

### GET /voices

List all available voices.

### GET /health

Health check endpoint.

## Project Structure

```
web-text2speech/
├── app.py              # FastAPI backend
├── requirements.txt    # Python dependencies
├── kokoro-v1.0.onnx    # Kokoro model (310MB)
├── voices-v1.0.bin     # Voice embeddings (25MB)
├── static/
│   ├── index.html      # Web UI
│   ├── script.js       # Frontend JavaScript
│   └── style.css       # Styles
└── README.md
```

## Credits

Built using [Google Gemini CLI (Antigravity)](https://github.com/google-gemini/gemini-cli) with **Claude Opus 4** 🤖

Powered by [Kokoro TTS](https://github.com/nazdridoy/kokoro-tts) - Apache 2.0 License

## License

MIT License
