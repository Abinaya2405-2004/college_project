from googletrans import Translator

translator = Translator()

def translate_message(message: str, target_lang: str) -> str:
    try:
        result = translator.translate(message, dest=target_lang)
        return result.text
    except Exception as e:
        return f"Translation error: {str(e)}"
