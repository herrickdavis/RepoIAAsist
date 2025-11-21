from fastapi import APIRouter, UploadFile, File
from services.drive_service import subir_archivo_drive

router = APIRouter(prefix="/drive", tags=["Drive"])

@router.post("/upload")
async def upload_drive(file: UploadFile = File(...)):
    return subir_archivo_drive(file)
