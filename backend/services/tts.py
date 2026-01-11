from gtts import gTTS

def convert_text_to_audio(message: str, lang: str) -> str:
    filename = f"audio_{lang}.mp3"
    tts = gTTS(text=message, lang=lang)
    tts.save(filename)
    return filename
