from langdetect import detect

def detect_language(text):
    """Detect the language of the input text"""
    try:
        if not text or len(text.strip()) == 0:
            return "unknown"
        
        language = detect(text)
        return language
    
    except Exception as e:
        print(f"Error detecting language: {str(e)}")
        return "unknown"