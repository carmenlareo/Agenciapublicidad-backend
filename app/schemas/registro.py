from pydantic import BaseModel, EmailStr

class RegistroPresupuestoCompleto(BaseModel):
    nombre: str
    email: EmailStr
    telefono: str
    empresa: str
    descripcion: str
