import os
from dotenv import load_dotenv
from google.cloud import firestore

load_dotenv()

# GOOGLE_APPLICATION_CREDENTIALS debe apuntar al service-account.json
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

_db = firestore.Client(project=os.getenv("GOOGLE_PROJECT_ID"))


def guardar_nota(user_id: str, data: dict):
    doc_ref = _db.collection("notes").document()
    data["user_id"] = user_id
    doc_ref.set(data)
    return {"id": doc_ref.id}


def guardar_tarea(user_id: str, data: dict):
    doc_ref = _db.collection("tasks").document()
    data["user_id"] = user_id
    doc_ref.set(data)
    return {"id": doc_ref.id}


def guardar_evento(user_id: str, data: dict):
    doc_ref = _db.collection("calendar_events").document()
    data["user_id"] = user_id
    doc_ref.set(data)
    return {"id": doc_ref.id}


def listar_notas(user_id: str):
    docs = _db.collection("notes").where("user_id", "==", user_id).stream()
    return [{**d.to_dict(), "id": d.id} for d in docs]


def listar_tareas(user_id: str):
    docs = _db.collection("tasks").where("user_id", "==", user_id).stream()
    return [{**d.to_dict(), "id": d.id} for d in docs]
