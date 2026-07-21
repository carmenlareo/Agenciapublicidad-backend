from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.db_connection import SessionLocal
from app.models.presupuesto import Presupuesto, EstadoPresupuesto
from app.schemas.presupuesto import PresupuestoCreate
from app.schemas.presupuesto import PresupuestoSimple
from app.schemas.registro import RegistroPresupuestoCompleto
from app.models.cliente import Cliente
from datetime import date
from sqlalchemy.orm import joinedload
from app.models.presupuesto import Presupuesto


router = APIRouter(prefix="/presupuestos", tags=["Presupuestos"])

# Dependencia para obtener la sesión de la base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 1. LISTAR
@router.get("/")
def listar_presupuestos(db: Session = Depends(get_db)):
    presupuestos = db.query(Presupuesto).all()
    return presupuestos



# 2. CREAR
@router.post("/", response_model=PresupuestoSimple)
def crear_presupuesto(presupuesto: PresupuestoCreate, db: Session = Depends(get_db)):
    nuevo_presupuesto = Presupuesto(**presupuesto.dict())
    db.add(nuevo_presupuesto)
    db.commit()

    # Volvemos a consultar el presupuesto recién creado cargando la relación del cliente
    presupuesto_con_cliente = db.query(Presupuesto).options(
        joinedload(Presupuesto.cliente)
    ).filter(Presupuesto.id == nuevo_presupuesto.id).first()

    # Construimos la respuesta mapeando el nombre del cliente correctamente
    return PresupuestoSimple(
        id=presupuesto_con_cliente.id,
        descripcion=presupuesto_con_cliente.descripcion,
        monto=presupuesto_con_cliente.monto,
        estado=presupuesto_con_cliente.estado,
        fecha=presupuesto_con_cliente.fecha,
        cliente_id=presupuesto_con_cliente.cliente_id,
        nombre_cliente=presupuesto_con_cliente.cliente.nombre if presupuesto_con_cliente.cliente else "Sin cliente"
    )



# 3. OBTENER
@router.get("/", response_model=list[PresupuestoSimple])
def obtener_presupuestos(db: Session = Depends(get_db)):
    # Hacemos un join explícito para traer la tabla Cliente junto con Presupuesto
    resultados = db.query(Presupuesto, Cliente).outerjoin(Cliente, Presupuesto.cliente_id == Cliente.id).all()

    presupuestos_con_nombre = []
    for presupuesto, cliente in resultados:
        p_dict = {
            "id": presupuesto.id,
            "descripcion": presupuesto.descripcion,
            "monto": presupuesto.monto,
            "estado": presupuesto.estado,
            "fecha": presupuesto.fecha,
            "cliente_id": presupuesto.cliente_id,
            "nombre_cliente": cliente.nombre if cliente else str(presupuesto.cliente_id)
        }
        presupuestos_con_nombre.append(p_dict)

    return presupuestos_con_nombre

# 4. ACTUALIZAR
@router.put("/{presupuesto_id}")
def actualizar_presupuesto(presupuesto_id: int, presupuesto: PresupuestoCreate, db: Session = Depends(get_db)):
    db_presupuesto = db.query(Presupuesto).filter(Presupuesto.id == presupuesto_id).first()
    for key, value in presupuesto.dict().items():
        setattr(db_presupuesto, key, value)
    db.commit()
    return db_presupuesto

# 5. ELIMINAR
@router.delete("/{presupuesto_id}")
def eliminar_presupuesto(presupuesto_id: int, db: Session = Depends(get_db)):
    db_presupuesto = db.query(Presupuesto).filter(Presupuesto.id == presupuesto_id).first()
    db.delete(db_presupuesto)
    db.commit()
    return {"mensaje": "Presupuesto eliminado"}


@router.post("/registro-completo")
def alta_cliente_y_presupuesto(datos: RegistroPresupuestoCompleto, db: Session = Depends(get_db)):
    # 1. Buscamos si el cliente ya existe
    cliente = db.query(Cliente).filter(Cliente.email == datos.email).first()

    # 2. Si no existe, lo creamos
    if not cliente:
        cliente = Cliente(
            nombre=datos.nombre,
            email=datos.email,
            telefono=datos.telefono,
            empresa=datos.empresa
        )
        db.add(cliente)
        db.commit()
        db.refresh(cliente)

    # 3. Creamos el presupuesto asignado a ese cliente (nuevo o existente)
    nuevo_presupuesto = Presupuesto(
        cliente_id=cliente.id,
        descripcion=datos.descripcion,
        monto=0.0,
        fecha=date.today(),
        estado=EstadoPresupuesto.PENDIENTE
    )

    db.add(nuevo_presupuesto)
    db.commit()

    return {"mensaje": "Alta exitosa", "cliente": cliente.nombre, "presupuesto_id": nuevo_presupuesto.id}
