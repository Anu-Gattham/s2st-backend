from fastapi import APIRouter, UploadFile, File
import base64
import time
import os

from services.asr import transcribe_audio
from services.translation import translate_text
from services.tts import text_to_speech
from services.lid import detect_language

router = APIRouter(tags=["Audio Processing"])

# Make sure output folder exists
if not os.path.exists("output"):
    os.makedirs("output")

def encode_audio(path):
    """Encode audio file to base64 string"""
    try:
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        return None

@router.post("/process-audio/")
async def process_audio(file: UploadFile = File(...)):
    """Process audio: ASR -> Language Detection -> Translation -> TTS"""
    
    start = time.time()
    temp_path = None
    
    try:
        # ✅ FIXED: Save file inside output folder
        temp_path = os.path.join("output", f"temp_{file.filename}")

        with open(temp_path, "wb") as f:
            f.write(await file.read())

        # ASR - Speech to Text
        text = transcribe_audio(temp_path)

        # Language detection
        lang = detect_language(text)

        # Translation
        translated = translate_text(text)

        # TTS - Text to Speech
        output_audio = text_to_speech(translated)

        # Convert audio to base64
        audio_base64 = encode_audio(output_audio)

        end = time.time()

        return {
            "transcription": text,
            "detected_language": lang,
            "translation": translated,
            "processing_time": f"{end - start:.2f} sec",
            "audio_base64": audio_base64
        }
    
    except Exception as e:
        return {"error": str(e)}
    
    finally:
        # Clean temp file
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)