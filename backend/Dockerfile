# Imagen base
FROM python:3.12-slim

# Evitar buffer
ENV PYTHONUNBUFFERED=1

# Crear carpeta
WORKDIR /app

# Copiar dependencias
COPY requirements.txt .

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el proyecto completo
COPY . .

# Puerto FastAPI
EXPOSE 8080

# Comando de arranque (Cloud Run usa 8080 por defecto)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
