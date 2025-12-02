# 🐍 Backend FastAPI + SQLAlchemy + PostgreSQL

Backend moderno con FastAPI, SQLAlchemy ORM y PostgreSQL usando Docker.

## 🚀 Características

- ✅ **FastAPI** - Framework moderno y rápido
- ✅ **SQLAlchemy** - ORM completo y robusto
- ✅ **PostgreSQL** - Base de datos relacional
- ✅ **Docker Compose** - Orquestación completa
- ✅ **Pydantic** - Validación de datos
- ✅ **Passlib + Bcrypt** - Hashing de contraseñas
- ✅ **Documentación automática** (Swagger/ReDoc)
- ✅ **CRUD completo de usuarios**
- ✅ **Arquitectura limpia y escalable**

## 📦 Estructura

```
backend/
├── app/
│   ├── api/v1/
│   │   ├── endpoints/
│   │   │   └── users.py      # Endpoints de usuarios
│   │   └── api.py            # Router principal
│   ├── core/
│   │   ├── config.py         # Configuración
│   │   └── security.py       # Hashing passwords
│   ├── db/
│   │   └── session.py        # Sesión SQLAlchemy
│   ├── models/
│   │   └── user.py           # Modelo User
│   ├── schemas/
│   │   └── user.py           # Schemas Pydantic
│   └── main.py               # App principal
├── Dockerfile
├── requirements.txt
└── .env
```

## 🎯 Modelo de Usuario

La tabla `users` contiene:

- `id` - Primary key
- `email` - Email único
- `username` - Nombre de usuario único
- `full_name` - Nombre completo (opcional)
- `hashed_password` - Contraseña hasheada con bcrypt
- `is_active` - Estado del usuario
- `is_superuser` - Indica si es superusuario
- `created_at` - Fecha de creación
- `updated_at` - Fecha de actualización

## 🚀 Inicio Rápido

### Con Docker (Recomendado)

```bash
# Desde la raíz del proyecto
docker-compose up -d --build

# Ver logs
docker-compose logs -f backend

# Detener
docker-compose down
```

## 🌐 URLs

- **API**: http://localhost:8000
- **Documentación Swagger**: http://localhost:8000/docs
- **Documentación ReDoc**: http://localhost:8000/redoc
- **Adminer (DB Manager)**: http://localhost:8080

## 📚 Endpoints de Usuarios

Base URL: `/api/v1`

| Método | Endpoint                     | Descripción                  |
| ------ | ---------------------------- | ---------------------------- |
| POST   | `/users`                     | Crear usuario                |
| GET    | `/users`                     | Listar usuarios (paginado)   |
| GET    | `/users/{user_id}`           | Obtener usuario por ID       |
| GET    | `/users/username/{username}` | Obtener usuario por username |
| PUT    | `/users/{user_id}`           | Actualizar usuario           |
| DELETE | `/users/{user_id}`           | Eliminar usuario             |
| POST   | `/users/verify-password`     | Verificar contraseña         |

### Ejemplos de Uso

#### Crear Usuario

```bash
curl -X POST "http://localhost:8000/api/v1/users" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "username": "johndoe",
    "full_name": "John Doe",
    "password": "securepass123"
  }'
```

#### Listar Usuarios

```bash
curl "http://localhost:8000/api/v1/users?skip=0&limit=10"
```

#### Obtener Usuario

```bash
curl "http://localhost:8000/api/v1/users/1"
```

## 🗃️ Base de Datos

### Credenciales

- **Server**: postgres
- **User**: app_user
- **Password**: app_pass
- **Database**: app_db

### Comandos SQL útiles

```sql
-- Ver usuarios
SELECT id, username, email, is_active, created_at FROM users;

-- Ver estructura de la tabla
\d users
```

## 🔐 Seguridad

- Contraseñas hasheadas con **bcrypt**
- Validación de emails con **email-validator**
- Validación de datos con **Pydantic**
- Sin exposición de contraseñas en respuestas
- CORS configurado

## 🧪 Testing con Swagger

1. Abre http://localhost:8000/docs
2. Expande el endpoint que quieras probar
3. Click en "Try it out"
4. Completa los datos
5. Click en "Execute"
