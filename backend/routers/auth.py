from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse
import json
import urllib.parse
from utils.google_client import generar_url_auth_google, intercambiar_codigo

router = APIRouter(prefix="/auth", tags=["Auth"])

# ----------------------------
# 1. FRONTEND SOLICITA LOGIN
# ----------------------------
@router.get("/google")
def login_google():
    # El frontend debe redirigir a esta URL
    auth_url = generar_url_auth_google()
    return {"url": auth_url}


# ----------------------------
# 2. GOOGLE REDIRIGE AQUÍ DESPUÉS DE LOGIN
# ----------------------------
@router.get("/google/callback")
def google_callback(code: str):
    """
    Google devuelve un "code".
    Backend lo intercambia por tokens.
    Y luego debe redirigir al FRONTEND con ese token.
    """

    # 1. Intercambiar code por tokens reales
    token_json = intercambiar_codigo(code)

    # 2. Convertir token JSON a string URL-safe
    encoded_token = urllib.parse.quote(json.dumps(token_json))

    # 3. URL DE TU FRONTEND
    #FRONTEND_URL = "http://localhost:5174/auth/success"
    # FRONTEND_URL = "https://effulgent-centaur-b1f6b0.netlify.app/auth/success"
    import os
    FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173/auth/success")

    # 4. Redirigir al FRONTEND con el token
    redirect_url = f"{FRONTEND_URL}?token={encoded_token}"

    return RedirectResponse(url=redirect_url)
