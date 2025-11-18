from fastapi import HTTPException 

def validar_usuario(data):
    if not data.nombre.strip():
        raise HTTPException(status_code=400, datail="Nombre no puede estar vacio")

    if not data.cedula.strip():
        raise HTTPException(status_code=400, detail="Contraseña no puede estar vacia")