# archivo: app/main.py

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from .database import Base, engine, SessionLocal
from .schemas import UsuarioCreate
from .models import Usuario
from .auth import validar_usuario

# Servicios
from .services.contraloria import consultar_contraloria
from .services.ofac import consultar_ofac
from .services.personeria import consultar_personeria
from .services.policia import consultar_policia
from .services.procuraduria import consultar_procuraduria

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@app.post("/consultar")
def consultar(data: UsuarioCreate, db: Session = Depends(get_db)):

    validar_usuario(data)

    # Guardar en BD
    usuario = Usuario(
        nombre=data.nombre,
        cedula=data.cedula
    )
    db.add(usuario)
    db.commit()
    db.refresh(usuario)

    resultado = {
        "usuario": {
            "id": usuario.id,
            "nombre": usuario.nombre,
            "cedula": usuario.cedula
        },
        "fuentes": {}
    }


    if "contraloria" in data.consultas:
        r = consultar_contraloria(data.nombre, data.cedula)

        if r.get("ok") and "NO SE ENCONTRARON" in r.get("mensaje", "").upper():
            resultado["fuentes"]["contraloria"] = "No tienes antecedentes"
        else:
            resultado["fuentes"]["contraloria"] = r

    if "procuraduria" in data.consultas:
        r = consultar_procuraduria(data.nombre, data.cedula)

        texto = r.get("resultado", "").lower()
        if "no registra" in texto or "no posee" in texto or "no tiene" in texto:
            resultado["fuentes"]["procuraduria"] = "No tienes antecedentes"
        else:
            resultado["fuentes"]["procuraduria"] = r

    if "policia" in data.consultas:
        resultado["fuentes"]["policia"] = consultar_policia(data.cedula)

    if "personeria" in data.consultas:
        r = consultar_personeria(data.nombre, data.cedula)
        texto = r.get("raw", "").lower()

        if "no registra" in texto or "sin antecedentes" in texto:
            resultado["fuentes"]["personeria"] = "No tienes antecedentes"
        else:
            resultado["fuentes"]["personeria"] = r


    if "ofac" in data.consultas:
        r = consultar_ofac(data.nombre)
        texto = r.get("raw", "").lower()

        if "no results" in texto or "no match" in texto:
            resultado["fuentes"]["ofac"] = "No tienes sanciones OFAC"
        else:
            resultado["fuentes"]["ofac"] = r

    return resultado
