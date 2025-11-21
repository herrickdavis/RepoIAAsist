from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import audio, auth, calendar, tasks, drive, notes
app = FastAPI(title="Asistente IA Backend")
# --- CONFIGURACIÓN CORS ---
app.add_middleware(
    CORSMiddleware,
    # Agrega aquí tu URL de Netlify
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "https://effulgent-centaur-b1f6b0.netlify.app" 
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# --------------------------
@app.get("/")
def root():
    return {"message": "Asistente IA Backend listo"}
app.include_router(audio.router)
app.include_router(auth.router)
app.include_router(calendar.router)
app.include_router(tasks.router)
app.include_router(drive.router)
app.include_router(notes.router)

'''
from fastapi import FastAPI
from routers import audio, notes, calendar, tasks, drive, auth

app = FastAPI(title="Asistente IA Backend")

app.include_router(audio.router)
app.include_router(notes.router)
app.include_router(calendar.router)
app.include_router(tasks.router)
app.include_router(drive.router)
app.include_router(auth.router)

@app.get("/")
def home():
    return {"message": "Asistente IA Backend listo"}
'''