import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

# CONFIGURA GEMINI
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# 🎯 MODELO CORRECTO PARA TU PROYECTO
MODEL_ID = "models/gemini-2.5-flash"

model = genai.GenerativeModel(MODEL_ID)

def procesar_texto(texto: str):
    prompt = f"""
    Del siguiente texto genera:
    1. Resumen breve
    2. Lista de tareas importantes (JSON válido)
    3. Recordatorios con fecha y hora
    4. Reuniones detectadas
    5. Ideas importantes
    6. Personas mencionadas

    Texto:
    {texto}
    """

    response = model.generate_content(prompt)
    return response.text


def transcribir_audio(audio_bytes: bytes):
    try:
        response = model.generate_content(
            [
                {
                    "mime_type": "audio/ogg",
                    "data": audio_bytes
                },
                {
                    "text": "Transcribe este audio exactamente como fue dicho, sin agregar explicaciones."
                }
            ]
        )

        return response.text

    except Exception as e:
        return f"Error procesando audio: {str(e)}"

'''
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def procesar_texto(texto: str):
    model = genai.GenerativeModel("gemini-1.5-pro-latest")

    prompt = f"""
    Del siguiente texto genera:
    1. Resumen breve
    2. Lista de tareas importantes en JSON
    3. Recordatorios con fecha y hora
    4. Reuniones detectadas
    5. Ideas importantes
    6. Personas mencionadas

    Texto:
    {texto}
    """

    response = model.generate_content(prompt)
    return response.text

def transcribir_audio(audio_bytes: bytes):
    try:
        # Enviar audio al modelo
        response = model.generate_content(
            [
                {
                    "mime_type": "audio/ogg",
                    "data": audio_bytes
                },
                {"text": "Transcribe este audio a texto sin agregar nada adicional."}
            ]
        )

        # Obtener la transcripción
        return response.text

    except Exception as e:
        return f"Error procesando audio: {str(e)}"
'''