import whisper

# Load Whisper model once at startup
try:
    model = whisper.load_model("base")
except Exception as e:
    print(f"Error loading Whisper model: {e}")
    model = None

def transcribe_audio(path):
    """Convert audio to text using Whisper ASR"""
    try:
        if model is None:
            return "Error: Model not loaded"
        
        result = model.transcribe(path)
        return result.get("text", "")
    
    except Exception as e:
        return f"Error in transcription: {str(e)}"