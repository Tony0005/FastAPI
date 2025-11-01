# KitchenAPI 🍳

API RESTful completa para gestionar chefs, recetas e ingredientes. Desarrollada con FastAPI, SQLAlchemy (modo asíncrono), Pydantic v2 y Alembic.

## 📋 Características

- ✅ Autenticación JWT (OAuth2)
- ✅ CRUD completo para Chefs, Recetas e Ingredientes
- ✅ Relaciones: Chef → Recetas (uno a muchos), Recetas ↔ Ingredientes (muchos a muchos)
- ✅ Soft Delete implementado
- ✅ Timestamps automáticos (created_at, updated_at)
- ✅ Paginación en endpoints de listado
- ✅ Validaciones con Pydantic v2
- ✅ Migraciones de base de datos con Alembic
- ✅ Tests automatizados con pytest

## 🚀 Inicio Rápido con Docker

### Requisitos Previos

- Docker Desktop instalado y en ejecución
- Git (opcional)

### Pasos

1. **Clona o descarga el repositorio**
   ```bash
   git clone <tu-repositorio>
   cd FastAPI
   ```

2. **Crea el archivo `.env`**
   ```bash
   # Windows PowerShell
   Copy-Item .env.example .env
   
   # Linux/Mac
   cp .env.example .env
   ```
   
   Edita `.env` y cambia `SECRET_KEY` por un valor seguro (puedes generar uno con Python):
   ```python
   import secrets
   print(secrets.token_urlsafe(32))
   ```

3. **Construye y levanta los contenedores**
   ```bash
   docker compose up --build
   ```

4. **Accede a la API**
   - Documentación interactiva: http://localhost:8002/docs
   - Documentación alternativa: http://localhost:8002/redoc
   - API root: http://localhost:8002/

### Servicios Docker

- **app**: Aplicación FastAPI (puerto 8002)
- **db**: PostgreSQL 15 (puerto 5432)
- **alembic**: Ejecuta migraciones automáticamente

## 💻 Ejecución Local (Sin Docker)

### Requisitos Previos

- Python 3.11+
- PostgreSQL 14+ instalado y en ejecución
- pip (gestor de paquetes de Python)

### Pasos

1. **Clona o descarga el repositorio**
   ```bash
   git clone <tu-repositorio>
   cd FastAPI
   ```

2. **Crea un entorno virtual**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # Linux/Mac
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instala las dependencias**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configura la base de datos PostgreSQL**
   
   Crea una base de datos llamada `kitchen`:
   ```sql
   CREATE DATABASE kitchen;
   ```
   
   O usando psql:
   ```bash
   createdb kitchen
   ```

5. **Configura las variables de entorno**
   
   Crea un archivo `.env` a partir de `.env.example`:
   ```bash
   # Windows PowerShell
   Copy-Item .env.example .env
   
   # Linux/Mac
   cp .env.example .env
   ```
   
   Edita `.env` y configura las URLs de base de datos para localhost:
   ```env
   DATABASE_URL=postgresql+asyncpg://postgres:TU_PASSWORD@localhost:5432/kitchen
   SYNC_DATABASE_URL=postgresql+psycopg2://postgres:TU_PASSWORD@localhost:5432/kitchen
   ```
   
   **Importante**: Reemplaza `postgres` y `TU_PASSWORD` con tu usuario y contraseña de PostgreSQL.

6. **Ejecuta las migraciones**
   ```bash
   alembic upgrade head
   ```

7. **Inicia el servidor de desarrollo**
   ```bash
   uvicorn app.main:app --reload
   ```

8. **Accede a la API**
   - Documentación interactiva: http://localhost:8000/docs
   - Documentación alternativa: http://localhost:8000/redoc

## 🧪 Ejecutar Tests

### Con Docker

Si estás ejecutando la aplicación con Docker, ejecuta los tests dentro del contenedor:

```bash
docker compose exec app pytest test/ -v
```

### Sin Docker (Local)

Con el entorno virtual activado:

```bash
pytest test/ -v
```

Para ver más detalles:

```bash
pytest test/ -v --tb=short
```

**Nota**: Los tests usan SQLite en memoria, por lo que no requieren una base de datos PostgreSQL configurada para ejecutarse.

## 📚 Endpoints Principales

### Autenticación
- `POST /auth/register` - Registrar nuevo usuario
- `POST /auth/login` - Iniciar sesión y obtener token JWT

### Chefs
- `GET /chefs/me` - Obtener perfil del usuario actual (requiere autenticación)
- `GET /chefs/` - Listar chefs con paginación

### Recetas
- `POST /recipes/` - Crear receta (requiere autenticación)
- `GET /recipes/` - Listar recetas con paginación
- `GET /recipes/{id}` - Obtener receta por ID
- `PUT /recipes/{id}` - Actualizar receta (solo el propietario)
- `DELETE /recipes/{id}` - Eliminar receta (soft delete, solo el propietario)

### Ingredientes
- `POST /ingredients/` - Crear ingrediente (requiere autenticación)
- `GET /ingredients/` - Listar ingredientes con paginación
- `GET /ingredients/{id}` - Obtener ingrediente por ID
- `PUT /ingredients/{id}` - Actualizar ingrediente (requiere autenticación)
- `DELETE /ingredients/{id}` - Eliminar ingrediente (soft delete, requiere autenticación)

## 🔐 Autenticación

La API usa JWT (JSON Web Tokens). Para usar endpoints protegidos:

1. Registra un usuario: `POST /auth/register`
2. Inicia sesión: `POST /auth/login` (obtienes el `access_token`)
3. Usa el token en el header:
   ```
   Authorization: Bearer <tu_access_token>
   ```

En la documentación interactiva (Swagger UI), haz clic en el botón **"Authorize"** y pega el token.

## 📁 Estructura del Proyecto

```
FastAPI/
├── app/
│   ├── main.py              # Punto de entrada de la aplicación
│   ├── core/
│   │   ├── config.py        # Configuración y variables de entorno
│   │   └── security.py      # JWT, hashing de contraseñas
│   ├── db/
│   │   ├── base.py          # Mixins (Timestamp, SoftDelete)
│   │   └── session.py       # Configuración de SQLAlchemy async
│   ├── models/              # Modelos SQLAlchemy
│   │   ├── user.py
│   │   ├── recipe.py
│   │   └── ingredient.py
│   ├── schemas/             # Schemas Pydantic
│   │   ├── auth.py
│   │   ├── user.py
│   │   ├── recipe.py
│   │   └── ingredient.py
│   ├── routers/             # Endpoints de la API
│   │   ├── auth.py
│   │   ├── chefs.py
│   │   ├── recipes.py
│   │   └── ingredients.py
│   ├── middleware/
│   │   └── timing.py        # Middleware de tiempo de respuesta
│   └── utils/
│       └── pagination.py    # Utilidades de paginación
├── alembic/                 # Migraciones de base de datos
│   ├── env.py
│   └── versions/
├── test/                    # Tests automatizados
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_chefs.py
│   ├── test_recipes.py
│   └── test_ingredients.py
├── .env.example             # Ejemplo de variables de entorno
├── docker-compose.yml       # Configuración de Docker
├── Dockerfile               # Imagen de Docker
├── requirements.txt         # Dependencias de Python
└── README.md               # Este archivo
```

## 🛠️ Tecnologías Utilizadas

- **FastAPI**: Framework web moderno y rápido
- **SQLAlchemy 2.0**: ORM con soporte asíncrono
- **Pydantic v2**: Validación de datos
- **Alembic**: Migraciones de base de datos
- **PostgreSQL**: Base de datos relacional
- **JWT**: Autenticación stateless
- **pytest**: Framework de testing
- **Docker**: Contenedorización

## 📝 Variables de Entorno

Copia `.env.example` a `.env` y configura:

- `SECRET_KEY`: Clave secreta para JWT (genera una segura)
- `DATABASE_URL`: URL de conexión async (asyncpg)
- `SYNC_DATABASE_URL`: URL de conexión sync (psycopg2, para Alembic)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Tiempo de expiración del token (default: 60)

## 🐛 Troubleshooting

### Error: "docker no se reconoce"
- Asegúrate de que Docker Desktop esté instalado y en ejecución
- Reinicia el terminal o el IDE después de instalar Docker

### Error: "port already in use"
- Cambia el puerto en `docker-compose.yml` (línea `8002:8000` → `8003:8000`)
- O detén el proceso que está usando el puerto

### Error de migraciones
- Asegúrate de que PostgreSQL esté corriendo
- Verifica las credenciales en `.env`
- Ejecuta manualmente: `alembic upgrade head`

### Error de módulo no encontrado
- Verifica que el entorno virtual esté activado
- Reinstala dependencias: `pip install -r requirements.txt`

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso educativo.

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor, abre un issue o un pull request.

