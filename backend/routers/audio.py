from fastapi import APIRouter, UploadFile, File
from services.gemini_service import transcribir_audio

router = APIRouter(prefix="/audio", tags=["Audio"])

@router.post("/upload")
async def upload_audio(file: UploadFile = File(...)):
    audio_bytes = await file.read()
    text = transcribir_audio(audio_bytes)
    return {"transcripcion": text}
