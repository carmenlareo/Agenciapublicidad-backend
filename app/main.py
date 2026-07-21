from fastapi import FastAPI
from app.schemas.cliente import ClienteCreate
from app.routers.presupuesto import router as presupuesto_router
from app.routers.cliente import router as cliente_router
from app.routers import auth
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="API Agencia de Publicidad",
    description="API REST para gestión de agencia de publicidad"
)

# Configuración de CORS
origins = [
    "http://localhost:5173",  # El puerto por defecto de tu frontend en Vite
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,          # Orígenes permitidos
    allow_credentials=True,
    allow_methods=["*"],            # Permitir todos los métodos (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],            # Permitir todas las cabeceras
)

# Registra los routers
app.include_router(presupuesto_router)
app.include_router(cliente_router)
app.include_router(auth.router)

@app.get("/")
def read_root():
    return {"message": "Bienvenido a la API de Agencia de Publicidad"}

