from gtts import gTTS
import os

def text_to_speech(text):
    """Convert text to speech using Google Text-to-Speech"""
    try:
        # Ensure output directory exists
        os.makedirs("output", exist_ok=True)
        
        path = "output/output.mp3"
        
        # Generate speech
        tts = gTTS(text=text, lang="hi", slow=False)
        tts.save(path)
        
        return path
    
    except Exception as e:
        print(f"Error in text-to-speech: {str(e)}")
        return None