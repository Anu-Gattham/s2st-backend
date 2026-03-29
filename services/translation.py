def translate_text(text):
    """Translate text with demo translation rules"""
    try:
        text_lower = text.lower()

        # Demo translation - English to Hindi
        translation_map = {
            "hello": "नमस्ते",
            "how are you": "आप कैसे हैं",
            "thank you": "धन्यवाद",
            "good morning": "सुप्रभात",
            "goodbye": "अलविदा",
        }
        
        for english, hindi in translation_map.items():
            if english in text_lower:
                return hindi
        
        # If no match found, return original text
        return text
    
    except Exception as e:
        return f"Error in translation: {str(e)}"