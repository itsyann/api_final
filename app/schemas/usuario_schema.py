from pydantic import BaseModel
from typing import Optional

class UsuarioBase(BaseModel):
    nome: str
    email: str

class UsuarioCreate(UsuarioBase):
    senha: str
    ativo: Optional[bool] = True
    admin: Optional[bool] = False

class UsuarioLogin(BaseModel):
    email: str
    senha: str

class UsuarioResponse(UsuarioBase):
    id: int
    ativo: bool
    admin: bool

    class Config:

        from_attributes = True