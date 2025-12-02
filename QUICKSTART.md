# 🚀 Guía de Inicio Rápido

## Prerrequisitos

1. **Docker Desktop** instalado y corriendo
2. **Node.js** (v18 o superior)
3. **Git** (opcional)

## Paso 1: Iniciar Backend

### Opción A: Usando el script (Windows)

```bash
# Doble clic en:
start-backend.bat
```

### Opción B: Usando el script (Linux/Mac)

```bash
chmod +x start-backend.sh
./start-backend.sh
```

### Opción C: Comandos manuales

```bash
# Asegúrate de que Docker Desktop esté corriendo

# Levantar servicios
docker-compose up -d --build

# Ver logs
docker-compose logs -f backend

# Verificar estado
docker-compose ps
```

## Paso 2: Iniciar Frontend

```bash
# Instalar dependencias (solo primera vez)
npm install

# Iniciar frontend
npm run dev
```

## Paso 3: Verificar que todo funciona

### Backend

- API: http://localhost:8000
- Documentación: http://localhost:8000/docs
- Health check: http://localhost:8000/health

### Frontend

- App: http://localhost:5173

### Base de Datos

- Adminer: http://localhost:8080
  - Sistema: PostgreSQL
  - Servidor: postgres
  - Usuario: pokemon_user
  - Contraseña: pokemon_pass
  - Base de datos: pokemon_db

## Comandos Útiles

```bash
# Ver logs del backend
docker-compose logs -f backend

# Ver logs de PostgreSQL
docker-compose logs -f postgres

# Reiniciar servicios
docker-compose restart

# Detener todo
docker-compose down

# Limpiar todo (incluye datos)
docker-compose down -v

# Reconstruir desde cero
docker-compose up -d --build --force-recreate
```

## Troubleshooting

### "Docker no está corriendo"

1. Abre Docker Desktop
2. Espera a que el ícono se ponga verde
3. Vuelve a ejecutar el script

### "Puerto 8000 ya en uso"

```bash
# Ver qué está usando el puerto
netstat -ano | findstr :8000

# Detener servicios de Docker
docker-compose down
```

### "Error conectando a PostgreSQL"

```bash
# Reiniciar PostgreSQL
docker-compose restart postgres

# Ver logs
docker-compose logs postgres
```

### Frontend no conecta con backend

1. Verifica que el backend esté corriendo: http://localhost:8000
2. Revisa la URL de la API en el código del frontend
3. Verifica CORS en `backend/app/core/config.py`

## Desarrollo

### Actualizar dependencias del backend

```bash
# Entrar al contenedor
docker-compose exec backend bash

# Instalar nueva dependencia
pip install nombre-paquete

# Actualizar requirements.txt
pip freeze > requirements.txt
```

### Ver base de datos

```bash
# Conectarse a PostgreSQL
docker-compose exec postgres psql -U pokemon_user -d pokemon_db

# Comandos útiles en psql:
# \dt - listar tablas
# \d nombre_tabla - ver estructura de tabla
# SELECT * FROM pokemons LIMIT 10; - consultar datos
# \q - salir
```

## Recursos

- [Backend README](./backend/README.md) - Documentación detallada del backend
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [PokeAPI](https://pokeapi.co/docs/v2)
