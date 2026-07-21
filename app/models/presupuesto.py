import enum
from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import relationship
from app.database.db_connection import Base
from enum import Enum

# Define el Enum así, de forma limpia
class EstadoPresupuesto(str, enum.Enum):
    PENDIENTE = "pendiente"
    ACEPTADO = "aceptado"
    ENVIADO_POR_WHASAP = "enviado_por_whasap"
    RECHAZADO = "rechazado"
    PAGADO = "pagado"

class Presupuesto(Base):
    __tablename__ = "presupuestos"

    id = Column(Integer, primary_key=True, index=True)
    # Validamos que siempre exista una relación con un cliente
    cliente_id = Column(Integer, ForeignKey("clientes.id"), nullable=True)
    fecha = Column(Date, nullable=False)
    descripcion = Column(String, nullable=False)
    # Float para permitir decimales en el presupuesto


    monto = Column(Float, nullable=False)
    # Definimos el estado con un valor por defecto
    estado = Column(SQLEnum(EstadoPresupuesto), default=EstadoPresupuesto.PENDIENTE, nullable=False)
    cliente = relationship("Cliente", back_populates="presupuestos")