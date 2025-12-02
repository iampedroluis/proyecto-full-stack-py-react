# 🔴 PokeAPI Full Stack Project

Proyecto full-stack moderno con **Vite + React** (Frontend) y **FastAPI + PostgreSQL** (Backend) para consumir la [PokeAPI](https://pokeapi.co/).

## 🎯 Características

### Backend (Python FastAPI + PostgreSQL)

- ✅ FastAPI - Framework moderno y rápido
- ✅ PostgreSQL - Base de datos relacional
- ✅ Docker Compose - Orquestación completa
- ✅ SQLAlchemy ORM - Gestión de base de datos
- ✅ Sistema de caché inteligente
- ✅ Endpoints RESTful optimizados
- ✅ Documentación automática (Swagger/ReDoc)
- ✅ CRUD de favoritos en PostgreSQL
- ✅ Arquitectura limpia y escalable

### Frontend (Vite + React)

- ✅ Vite - Build tool ultrarrápido
- ✅ React - Librería UI moderna
- ✅ Diseño responsive y minimalista
- ✅ Hot Module Replacement (HMR)
- ✅ Cliente API con manejo de errores
- ✅ Búsqueda en tiempo real
- ✅ Visualización dinámica de datos

## 🚀 Inicio Rápido

### Con Docker (Recomendado)

```bash
# Levantar todo el stack (Backend + PostgreSQL)
docker-compose up -d

# Ver logs
docker-compose logs -f

# Detener
docker-compose down
```

### Frontend (Desarrollo)

```bash
# Instalar dependencias
npm install

# Ejecutar frontend
npm run dev
```

## 🌐 URLs

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Docs (Swagger)**: http://localhost:8000/docs
- **API Docs (ReDoc)**: http://localhost:8000/redoc
- **Adminer (DB Manager)**: http://localhost:8080
- **PostgreSQL**: localhost:5432

## 📁 Estructura del Proyecto

```
pythonapi/
├── src/                      # Frontend (Vite + React)
│   ├── components/          # Componentes React
│   ├── assets/             # Imágenes, iconos
│   ├── App.jsx             # Componente principal
│   ├── main.jsx            # Punto de entrada
│   └── index.css           # Estilos globales
│
├── backend/                 # Backend (FastAPI)
│   ├── app/
│   │   ├── api/            # Endpoints
│   │   │   └── v1/
│   │   ├── core/           # Configuración
│   │   ├── db/             # Base de datos
│   │   ├── models/         # Modelos SQLAlchemy
│   │   ├── schemas/        # Schemas Pydantic
│   │   ├── services/       # Lógica de negocio
│   │   └── main.py         # App principal
│   ├── Dockerfile
│   ├── requirements.txt
│   └── .env
│
├── docker-compose.yml       # Orquestación Docker
├── package.json            # Dependencias frontend
└── README.md              # Este archivo
```

## 📚 API Endpoints

Base URL: `http://localhost:8000/api/v1`

### Pokémon

| Método | Endpoint                    | Descripción            |
| ------ | --------------------------- | ---------------------- |
| GET    | `/pokemon`                  | Lista con paginación   |
| GET    | `/pokemon/search?q=pikachu` | Buscar por nombre      |
| GET    | `/pokemon/{id}`             | Detalles completos     |
| GET    | `/pokemon/{id}/stats`       | Estadísticas resumidas |

### Tipos

| Método | Endpoint        | Descripción              |
| ------ | --------------- | ------------------------ |
| GET    | `/types`        | Lista de todos los tipos |
| GET    | `/types/{type}` | Pokémon por tipo         |

### Favoritos (PostgreSQL)

| Método | Endpoint          | Descripción        |
| ------ | ----------------- | ------------------ |
| GET    | `/favorites`      | Lista de favoritos |
| POST   | `/favorites`      | Agregar favorito   |
| DELETE | `/favorites/{id}` | Eliminar favorito  |

### Otros

| Método | Endpoint            | Descripción                |
| ------ | ------------------- | -------------------------- |
| GET    | `/abilities/{name}` | Información de habilidades |

## 🔧 Stack Tecnológico

### Frontend

- **Vite 7** - Build tool ultrarrápido
- **React** - Librería UI moderna
- **CSS3** - Variables CSS y Grid/Flexbox
- **Fetch API** - Peticiones HTTP

### Backend

- **Python 3.11** - Lenguaje
- **FastAPI** - Framework web async
- **SQLAlchemy** - ORM
- **Pydantic** - Validación de datos
- **Uvicorn** - Servidor ASGI

### Base de Datos

- **PostgreSQL 16** - Base de datos relacional
- **Adminer** - Gestor de BD web

### DevOps

- **Docker** - Contenedorización
- **Docker Compose** - Orquestación

### Backend

- **Node.js** - Runtime
- **Express.js** - Framework web
- **Fetch API nativa** - Cliente HTTP
- **ES Modules** - Sistema de módulos moderno

### DevTools

- **Nodemon** - Auto-reload del servidor
- **Concurrently** - Ejecutar múltiples procesos

## 🎨 Características de Diseño

- 🎨 Paleta de colores moderna y vibrante
- 📱 100% responsive (mobile-first)

## 🛠️ Configuración

### Variables de Entorno Backend

El archivo `backend/.env` ya está configurado:

```env
DATABASE_URL=postgresql://pokemon_user:pokemon_pass@postgres:5432/pokemon_db
POKEAPI_BASE_URL=https://pokeapi.co/api/v2
API_V1_STR=/api/v1
PROJECT_NAME=PokeAPI Backend
DEBUG=True
```

### Conectar Frontend con Backend

El frontend debe apuntar a `http://localhost:8000/api/v1`

## 📦 Scripts Disponibles

| Script                   | Descripción                      |
| ------------------------ | -------------------------------- |
| `npm run dev`            | Inicia frontend con Vite         |
| `npm run build`          | Build de producción del frontend |
| `npm run preview`        | Preview del build                |
| `docker-compose up -d`   | Levantar backend + PostgreSQL    |
| `docker-compose down`    | Detener servicios                |
| `docker-compose logs -f` | Ver logs en tiempo real          |
| `npm run dev:server`     | Inicia backend con Nodemon       |
| `npm run dev:all`        | Inicia frontend y backend        |
| `npm run build`          | Build de producción              |
| `npm run preview`        | Preview del build                |
| `npm run start:server`   | Inicia servidor en producción    |

## 🐛 Troubleshooting

### El backend no inicia

- Verifica que el puerto 3000 esté libre
- Comprueba que las dependencias estén instaladas

### CORS errors

- Asegúrate de que el backend esté corriendo

## 🐛 Troubleshooting

### Docker no inicia

- Verifica que Docker Desktop esté corriendo
- Comprueba puertos disponibles: 8000, 5432, 8080

### Backend no conecta con PostgreSQL

```bash
# Reiniciar contenedores
docker-compose restart

# Ver logs de PostgreSQL
docker-compose logs postgres
```

## 🔗 Recursos

- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [PokeAPI Docs](https://pokeapi.co/docs/v2)
- [PostgreSQL Docs](https://www.postgresql.org/docs/)
- [Docker Compose Docs](https://docs.docker.com/compose/)
- [React Docs](https://react.dev/)
- [Vite Docs](https://vitejs.dev/)

## 📄 Licencia

MIT

## 👨‍💻 Autor

Desarrollado con ❤️ siguiendo las mejores prácticas de desarrollo web moderno.

---

**¡Disfruta atrapando Pokémon!** 🎮✨
docker-compose down -v
docker-compose up -d --build

```cas de desarrollo web moderno.

---

**¡Disfruta atrapando Pokémon!** 🎮✨
```
