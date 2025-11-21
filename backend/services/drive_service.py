from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseUpload
from utils.google_client import cargar_credenciales
import io


def subir_archivo_drive(file):
    """
    file: UploadFile (FastAPI)
    Sube el archivo a la carpeta raíz de tu Drive y devuelve el id y link.
    """
    creds = cargar_credenciales()
    service = build("drive", "v3", credentials=creds)

    contents = file.file.read()
    media = MediaIoBaseUpload(
        io.BytesIO(contents),
        mimetype=file.content_type,
        resumable=False
    )

    file_metadata = {"name": file.filename}

    drive_file = service.files().create(
        body=file_metadata,
        media_body=media,
        fields="id, webViewLink"
    ).execute()

    return {
        "file_id": drive_file.get("id"),
        "link": drive_file.get("webViewLink")
    }
