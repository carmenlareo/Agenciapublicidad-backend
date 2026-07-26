## Agencia publicidad Backend 
Agencia publicidad desarrollada con FastAPI y PostgreSQL.

## 👥 Equipo

Carmen Lareo — @carmenlareo
Proyecto desarrollado en el Bootcamp de Programación de Factoría F5.

## 🛠️ Tecnologías

Tecnología	Versión	Uso

Python - Lenguaje principal

FastAPI	Latest	Framework de la API REST

SQLAlchemy	2.0	ORM para la base de datos

PostgreSQL	18	Base de datos relacional

Pydantic	V2	Validación de datos

psycopg	3	Driver de conexión a PostgreSQL

pytest	Latest	Tests automáticos

uvicorn	

🚀 Instalación y ejecución
## 1. Clonar el repositorio
git clone https://github.com/carmenlareo/Agenciapublicidad-backend.git

## 2. Crear y activar el entorno virtual

python -m venv venv
.\venv\Scripts\activate

## 3. Instalar dependencias
pip install -r requirements.txt

## 4. Configurar variables de entorno
Crea un archivo .env en la raíz del proyecto basándote en .env.example:

APP_NAME=API agencia publicidad

APP_VERSION=1.0.0

APP_DESCRIPTION=API REST para gestión agencia publicidad

DB_HOST=localhost

DB_PORT=5432

DB_NAME=agencia-publicidad

DB_USER=postgres

DB_PASSWORD=TU_PASSWORD

## 5. Crear la base de datos
Crea una base de datos Agenciapublicidad-backend en PostgreSQL. Las tablas se crean automáticamente al arrancar el servidor.

## 6. Arrancar el servidor
uvicorn app.main:app --reload
uvicorn app.main:app --reload --port 8000

## Principios aplicados
KISS — cada archivo tiene una única responsabilidad
DRY — el patrón de 4 capas se repite igual para cada entidad
YAGNI — solo se implementa lo necesario para cada entidad
🔀 GitFlow
El proyecto usa GitFlow con ramas protegidas:

main — rama de producción (solo recibe merges desde develop)
develop — rama de desarrollo (integración de features)
feat/* — ramas de funcionalidades (una por entidad)

📚 Documentación automática
Con el servidor arrancado, accede a la documentación interactiva en:

Swagger UI: http://127.0.0.1:8000/docs
