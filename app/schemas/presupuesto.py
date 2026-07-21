from pydantic import BaseModel, Field, validator
from datetime import date
from typing import Optional
from app.models.presupuesto import EstadoPresupuesto
from pydantic import BaseModel, EmailStr


class PresupuestoBase(BaseModel):
    cliente_id: int = Field(..., gt=0, description="El ID del cliente debe ser un número positivo")
    fecha: date = Field(..., description="Fecha en formato YYYY-MM-DD")
    descripcion: str = Field(..., min_length=5, max_length=500, description="Detalle del servicio")
    monto: float = Field(..., gt=0, description="El monto debe ser mayor a 0")
    estado: EstadoPresupuesto = Field(default=EstadoPresupuesto.PENDIENTE)

    # Validamos que la fecha no sea una fecha en el futuro (opcional, según tu lógica de negocio)
    @validator('fecha')
    def fecha_no_futura(cls, v):
        if v > date.today():
            raise ValueError('La fecha no puede ser futura')
        return v

class PresupuestoSimple(BaseModel):
    id: int
    descripcion: str
    monto: float
    estado: str
    fecha: date
    cliente_id: int
    nombre_cliente: Optional[str] = "Sin cliente"

    class Config:
        from_attributes = True


class PresupuestoCreate(PresupuestoBase):
    pass