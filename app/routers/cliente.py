from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session
from app.database.db_connection import get_db
from app.models.cliente import Cliente
from app.schemas.cliente import ClienteCreate
from app.schemas.cliente import ClienteConPresupuestos
from pydantic import BaseModel, Field
from typing import List

router = APIRouter(
    prefix="/clientes",
    tags=["clientes"]
)


@router.get("/clientes-con-presupuestos", response_model=List[ClienteConPresupuestos])
def listar_clientes_y_presupuestos(db: Session = Depends(get_db)):
    # Esto traerá a todos los clientes junto con sus presupuestos relacionados
    return db.query(Cliente).all()


# 1. LISTAR
@router.get("/")
def listar_clientes(db: Session = Depends(get_db)):
    # 1. Consultar todos los clientes en la base de datos
    clientes = db.query(Cliente).all()
    # 2. Devolver la lista real
    return clientes

# 2. CREAR
@router.post("/")
def crear_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
    nuevo_cliente = Cliente(**cliente.dict())
    db.add(nuevo_cliente)
    db.commit()
    db.refresh(nuevo_cliente)
    return nuevo_cliente

# 3. OBTENER (por ID)
@router.get("/{cliente_id}")
def obtener_cliente(cliente_id: int):
    return {"mensaje": f"Obteniendo cliente con ID {cliente_id}"}

# 4. ACTUALIZAR
@router.put("/{cliente_id}")
def actualizar_cliente(cliente_id: int):
    return {"mensaje": f"Cliente {cliente_id} actualizado"}

# 5. ELIMINAR
@router.delete("/{cliente_id}")
def eliminar_cliente(cliente_id: int):
    return {"mensaje": f"Cliente {cliente_id} eliminado"}

