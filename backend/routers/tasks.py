from fastapi import APIRouter
from services.tasks_service import crear_tarea

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("/create")
def create_task(data: dict):
    return crear_tarea(data)
