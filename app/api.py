from fastapi import APIRouter, UploadFile, File
from app.services.whisper_services import transcribe
from app.services.toxicity_service import classify_toxicity
from app.utils.audio_utils import convert_to_wav
import os

router = APIRouter()

@router.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    temp_file = f"/tmp/{file.filename}"
    with open(temp_file, "wb") as f:
        f.write(await file.read())

    wav_path = convert_to_wav(temp_file)
    text = transcribe(wav_path)
    toxicity = classify_toxicity(text)

    os.remove(temp_file)
    os.remove(wav_path)

    return {
        "text": text,
        **toxicity
    }
