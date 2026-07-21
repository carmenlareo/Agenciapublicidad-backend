from sqlalchemy import Column, Integer, String
from app.database.db_connection import Base # Asegúrate de que esta sea tu ruta de importación de la base de datos

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False) # Guardaremos la contraseña cifrada aquí