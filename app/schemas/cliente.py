from typing import List
from pydantic import BaseModel, Field, EmailStr
from app.schemas.presupuesto import PresupuestoSimple

# 1. Esquema para los presupuestos (usado dentro del cliente)
class PresupuestoSimple(BaseModel):
    id: int
    descripcion: str
    monto: float
    estado: str

class Config:
        from_attributes = True

# 2. Esquema base del cliente (para creación o datos generales)
class ClienteBase(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=100)
    empresa: str = Field(default="Particular", max_length=100)
    email: EmailStr
    telefono: str = Field(..., min_length=9, max_length=20)

# 3. Esquema para listar clientes con sus presupuestos
class ClienteConPresupuestos(ClienteBase):
    id_cliente: int = Field(..., serialization_alias="id_cliente", validation_alias="id")
    nombre: str
    empresa: str
    email: str
    telefono: str
    presupuestos: List[PresupuestoSimple] = []


model_config = {
        "populate_by_name": True
    }

class ClienteCreate(ClienteBase): pass