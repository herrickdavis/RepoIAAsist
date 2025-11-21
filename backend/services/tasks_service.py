from googleapiclient.discovery import build
from utils.google_client import cargar_credenciales


def crear_tarea(data: dict):
    """
    data esperado:
    {
        "title": "Llamar a proveedor",
        "notes": "Revisar precios de insumos",
        "due": "2025-11-16T15:00:00.000Z"
    }
    """
    creds = cargar_credenciales()
    service = build("tasks", "v1", credentials=creds)

    task_body = {
        "title": data.get("title", "Tarea sin título"),
        "notes": data.get("notes", ""),
        "due": data.get("due"),  # en formato RFC3339
    }

    task = service.tasks().insert(tasklist="@default", body=task_body).execute()
    return {"task_id": task.get("id"), "status": task.get("status")}
