from fastapi import APIRouter
from services.gemini_service import procesar_texto

router = APIRouter(prefix="/notes", tags=["Notas"])

@router.post("/process")
def process_notes(data: dict):
    texto = data.get("texto", "")
    result = procesar_texto(texto)
    return {"result": result}
