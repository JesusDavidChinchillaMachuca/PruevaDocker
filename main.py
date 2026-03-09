from fastapi import FastAPI
from pathlib import Path

app = FastAPI()

ARCHIVO = "data/notas.txt"

def leer_notas():
    if not Path(ARCHIVO).exists():
        return []
    
    with open(ARCHIVO, "r") as f:
        return f.readlines()

def guardar_nota(nota: str):
    with open(ARCHIVO, "a") as f:
        f.write(nota + "\n")

@app.get("/")
def inicio():
    return {"mensaje": "API de Notas funcionando"}

@app.get("/notas")
def obtener_notas():
    notas = leer_notas()
    return {"notas": notas}

@app.post("/nota")
def crear_nota(nota: str):
    guardar_nota(nota)
    return {"mensaje": "Nota guardada"}

