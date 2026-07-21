from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.db_connection import get_db
from app.schemas.usuario import UsuarioLogin
from app.models.usuario import Usuario
from app.utils.security import verificar_password, crear_token

router = APIRouter(prefix="/auth", tags=["Autenticación"])


@router.post("/login")
def login(usuario_credenciales: UsuarioLogin, db: Session = Depends(get_db)):
    # 1. Buscar usuario en la BD
    usuario = db.query(Usuario).filter(Usuario.username == usuario_credenciales.username).first()

    # 2. Validar usuario y contraseña
    if not usuario or not verificar_password(usuario_credenciales.password, usuario.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales incorrectas"
        )

    # 3. Generar token
    token = crear_token({"sub": usuario.username})

    return {"access_token": token, "token_type": "bearer"}