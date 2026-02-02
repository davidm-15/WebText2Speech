"""
WebText2Speech - Text-to-Speech Web Application
Uses Kokoro TTS for high-quality speech synthesis with FastAPI
"""

import tempfile
import os
from fastapi import FastAPI, Form, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import Response
from fastapi.middleware.cors import CORSMiddleware
import soundfile as sf

# Initialize FastAPI app
app = FastAPI(
    title="WebText2Speech API",
    description="Convert text to speech using Kokoro TTS",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Kokoro TTS
print("Loading Kokoro TTS model... This may take a moment on first run.")
from kokoro_onnx import Kokoro

app_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(app_dir, "kokoro-v1.0.onnx")
voices_path = os.path.join(app_dir, "voices-v1.0.bin")

if not os.path.exists(model_path) or not os.path.exists(voices_path):
    raise RuntimeError(f"Kokoro model files not found. Please ensure kokoro-v1.0.onnx and voices-v1.0.bin are in {app_dir}")

kokoro_tts = Kokoro(model_path, voices_path)
print("Kokoro TTS model loaded successfully!")

# Available Kokoro voices
KOKORO_VOICES = [
    "af_alloy", "af_aoede", "af_bella", "af_heart", "af_jessica", "af_kore",
    "af_nicole", "af_nova", "af_river", "af_sarah", "af_sky",
    "am_adam", "am_echo", "am_eric", "am_fenrir", "am_liam", "am_michael",
    "am_onyx", "am_puck", "am_santa",
    "bf_alice", "bf_emma", "bf_isabella", "bf_lily",
    "bm_daniel", "bm_fable", "bm_george", "bm_lewis",
    "ef_dora", "em_alex", "em_santa",
    "ff_siwis",
    "hf_alpha", "hf_beta", "hm_omega", "hm_psi",
    "if_sara", "im_nicola",
    "jf_alpha", "jf_gongitsune", "jf_nezumi", "jf_tebukuro", "jm_kumo",
    "pf_dora", "pm_alex", "pm_santa",
    "zf_xiaobei"
]


@app.post("/synthesize")
async def synthesize_speech(
    text: str = Form(...),
    voice: str = Form("af_sarah"),
    speed: float = Form(1.0)
):
    """
    Convert text to speech and return audio file.
    Kokoro TTS handles chunking internally for long texts.
    """
    if not text or not text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    try:
        # Validate voice
        if voice not in KOKORO_VOICES:
            voice = "af_sarah"
        
        # Generate speech with Kokoro (handles chunking internally)
        samples, sample_rate = kokoro_tts.create(
            text=text.strip(),
            voice=voice,
            speed=speed,
            lang="en-us"
        )
        
        # Write to a temp file and read back
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp_file:
            tmp_path = tmp_file.name
        
        sf.write(tmp_path, samples, sample_rate)
        
        with open(tmp_path, "rb") as audio_file:
            audio_data = audio_file.read()
        
        os.unlink(tmp_path)
        
        return Response(
            content=audio_data,
            media_type="audio/wav",
            headers={
                "Content-Disposition": "attachment; filename=speech.wav"
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Speech synthesis failed: {str(e)}")


@app.get("/voices")
async def list_voices():
    """List available voices."""
    return {"voices": KOKORO_VOICES}


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "engine": "kokoro"}


# Mount static files (frontend)
static_dir = os.path.join(os.path.dirname(__file__), "static")
if os.path.exists(static_dir):
    app.mount("/", StaticFiles(directory=static_dir, html=True), name="static")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
