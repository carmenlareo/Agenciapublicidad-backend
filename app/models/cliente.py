from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database.db_connection import Base  # ESTA ES LA IMPORTACIÓN CORRECTA

class Cliente(Base):
    __tablename__ = "clientes"


    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    empresa = Column(String(100), nullable=False, default="Particular")
    email = Column(String(150), unique=True, nullable=False, index=True)
    telefono = Column(String(20), nullable=False)

    presupuestos = relationship("Presupuesto", back_populates="cliente")