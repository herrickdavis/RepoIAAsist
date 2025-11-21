from fastapi import APIRouter
from services.calendar_service import crear_evento

router = APIRouter(prefix="/calendar", tags=["Calendar"])

@router.post("/create")
def create_calendar_event(data: dict):
    return crear_evento(data)
