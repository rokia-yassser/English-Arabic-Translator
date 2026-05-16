from fastapi import FastAPI
from pydantic import BaseModel
from translator import translate_text
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TranslationRequest(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "Translator API is running"}

@app.post("/translate")
def translate(req: TranslationRequest):
    translated = translate_text(req.text)

    return {
        "translation": translated
    }