from typing import List, Annotated
from datetime import datetime
from pydantic import BaseModel, Field, StringConstraints

# Tipos “bonitos” con restricciones por campo
Name = Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)]
Tag  = Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)]

class ItemCreate(BaseModel):
    '''
    Modelo de entrada (lo que el cliente envía)

    Se usa cuando el cliente quiere crear o enviar datos al servidor.
    Solo incluye los campos que el usuario puede proporcionar.
    No contiene nada que el backend genere automáticamente (como id o created_at).
    '''
    # 1) name: cadena obligatoria, min_length=1 y quita espacios al principio/final.
    #    Field(...): “obligatorio”. examples aparece en la documentación OpenAPI (/docs).
    name: Name = Field(..., examples=["Notebook"])

    # 2) price: número en coma flotante, obligatorio y >= 0.
    price: float = Field(..., ge=0, examples=[9.99])

    # 3) tags: lista de cadenas (cada una con min_length=1 y strip),
    #    por defecto lista vacía (default_factory crea una nueva lista por instancia).
    tags: List[Tag] = Field(default_factory=list)

class ItemRead(ItemCreate):
    '''
    Modelo de salida (lo que el servidor devuelve)

    Se usa cuando el servidor responde con datos al cliente.
    Incluye toda la información, incluyendo campos generados automáticamente por la API.
    Puede heredar de ItemCreate para no repetir campos, pero añade cosas nuevas.
    '''
    # 4) El modelo de salida hereda los campos de ItemCreate
    #    y añade id (int) y created_at (datetime).
    id: int
    created_at: datetime

class ErrorDetail(BaseModel):
    code: str
    message: str    



## ------------ PASO 4 Autenticación JWT básica ----------------------

from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6)


class UserPublic(BaseModel):
    id: int
    email: EmailStr


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    sub: Optional[str] = None # email del usuario