import os
import json
from dotenv import load_dotenv

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow

load_dotenv()

SCOPES = [
    "https://www.googleapis.com/auth/calendar",
    "https://www.googleapis.com/auth/tasks",
    "https://www.googleapis.com/auth/drive.file",
]

CLIENT_SECRET_FILE = os.path.join(os.path.dirname(__file__), "client_secret.json")
TOKEN_FILE = os.path.join(os.path.dirname(__file__), "token.json")


def get_flow():
    """Crea el flujo OAuth2 con la configuración."""
    flow = Flow.from_client_secrets_file(
        CLIENT_SECRET_FILE,
        scopes=SCOPES,
        redirect_uri=os.getenv("GOOGLE_REDIRECT_URI"),
    )
    return flow


def generar_url_auth_google():
    """Devuelve la URL para que el usuario inicie sesión con Google."""
    flow = get_flow()
    auth_url, state = flow.authorization_url(
        access_type="offline",
        include_granted_scopes="true",
        prompt="consent"
    )

    # En un proyecto multiusuario deberíamos guardar el state por usuario.
    # Para este MVP lo ignoramos (no es perfecto pero sirve para arrancar).
    return auth_url


def intercambiar_codigo(code: str):
    """Intercambia el 'code' recibido en el callback por tokens y los guarda en disco."""
    flow = get_flow()
    flow.fetch_token(code=code)
    creds = flow.credentials

    guardar_credenciales(creds)

    return {
        "access_token": creds.token,
        "refresh_token": creds.refresh_token,
        "scopes": creds.scopes,
        "token_uri": creds.token_uri,
        "client_id": creds.client_id,
        "client_secret": creds.client_secret,
    }


def guardar_credenciales(creds: Credentials):
    data = {
        "token": creds.token,
        "refresh_token": creds.refresh_token,
        "token_uri": creds.token_uri,
        "client_id": creds.client_id,
        "client_secret": creds.client_secret,
        "scopes": creds.scopes,
    }
    with open(TOKEN_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def cargar_credenciales() -> Credentials:
    """Carga las credenciales desde token.json (para Calendar, Tasks, Drive)."""
    if not os.path.exists(TOKEN_FILE):
        raise RuntimeError("No existe token.json, primero haz el login en /auth/google")

    with open(TOKEN_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    creds = Credentials(
        token=data.get("token") or data.get("access_token"),
        refresh_token=data.get("refresh_token"),
        token_uri=data["token_uri"],
        client_id=data["client_id"],
        client_secret=data["client_secret"],
        scopes=data["scopes"],
    )

    return creds
