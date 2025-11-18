from pydantic import BaseModel, Field
from typing import List

class UsuarioCreate(BaseModel):
    nombre: str = Field(min_length=1)
    cedula: str = Field(min_length=1)
    consultas: List[str] = Field(default=[])


class UsuarioResponse(BaseModel):
    id: int
    nombre: str
    cedula: str
    consultas: List[str]

    class Config:
        orm_mode = True
