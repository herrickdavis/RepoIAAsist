from googleapiclient.discovery import build
from utils.google_client import cargar_credenciales


def crear_evento(data: dict):
    """
    data esperado (ejemplo):
    {
        "summary": "Reunión con cliente",
        "description": "Hablar sobre el proyecto",
        "start": "2025-11-15T15:00:00-05:00",
        "end": "2025-11-15T16:00:00-05:00"
    }
    """
    creds = cargar_credenciales()
    service = build("calendar", "v3", credentials=creds)

    event_body = {
        "summary": data.get("summary", "Evento sin título"),
        "description": data.get("description", ""),
        "start": {
            "dateTime": data.get("start"),
            "timeZone": "America/Lima",
        },
        "end": {
            "dateTime": data.get("end"),
            "timeZone": "America/Lima",
        },
    }

    event = service.events().insert(calendarId="primary", body=event_body).execute()
    return {"event_id": event.get("id"), "htmlLink": event.get("htmlLink")}
