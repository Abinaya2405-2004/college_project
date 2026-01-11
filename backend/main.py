from fastapi import FastAPI, Query
from services.translate import translate_message
from services.tts import convert_text_to_audio

app = FastAPI()

# Test API
@app.get("/")
def home():
    return {"message": "FastAPI is working!"}

# Translate message
@app.get("/translate")
def translate(msg: str = Query(...), lang: str = Query(...)):
    translated_text = translate_message(msg, lang)
    return {"translated_text": translated_text}

# Convert text to audio
@app.get("/tts")
def text_to_audio(msg: str = Query(...), lang: str = Query(...)):
    file_path = convert_text_to_audio(msg, lang)
    return {"audio_file": file_path}
