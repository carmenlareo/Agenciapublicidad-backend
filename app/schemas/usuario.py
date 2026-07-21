from pydantic import BaseModel

class UsuarioBase(BaseModel):
    username: str

class UsuarioLogin(UsuarioBase):
    password: str