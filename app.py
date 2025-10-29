from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn  

app = FastAPI()

# Configura CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],  
    allow_headers=["*"],  
)

# Ruta raíz
@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido."}

# Ruta con parámetro de ruta y parámetros de consulta
@app.get("/item/{item_id}")
def leer_item(item_id: int, q: str | None = None, activo: bool = True):
    return {"item_id": item_id, "q": q, "activo": activo}

# Ruta con parámetro de texto
@app.get("/saludo/{nombre}")
def saludo(nombre: str):
    return {"saludo": f"¡Hola, {nombre}!"}

# Ruta con parámetros de consulta
@app.get("/config")
def configuracion(modo: str = "produccion", version: float = 1.0):
    return {"modo": modo, "version": version}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)