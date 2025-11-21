import google.generativeai as genai

def transcribir_audio(audio_bytes: bytes):
    """
    Toma audio en bytes (ogg, mp3, m4a, wav)
    y devuelve la transcripción.
    """

    model = genai.GenerativeModel("gemini-1.5-flash")   # <-- MODELO CORRECTO

    response = model.generate_content(
        {
            "role": "user",
            "parts": [
                {"mime_type": "audio/ogg", "data": audio_bytes},   # <-- FORMATO CORRECTO
                "Transcribe el siguiente audio:"
            ]
        }
    )

    return response.text
