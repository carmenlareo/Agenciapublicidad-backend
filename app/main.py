from fastapi import FastAPI
from app.schemas.cliente import ClienteCreate
from app.routers.presupuesto import router as presupuesto_router
from app.routers.cliente import router as cliente_router

app = FastAPI(
    title="API Agencia de Publicidad",
    description="API REST para gestión de agencia de publicidad"
)

# Registra los routers
app.include_router(presupuesto_router)
app.include_router(cliente_router)

@app.get("/")
def read_root():
    return {"message": "Bienvenido a la API de Agencia de Publicidad"}

