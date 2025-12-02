@echo off
echo ================================================
echo   PokeAPI Backend - Docker Starter
echo ================================================
echo.

REM Verificar si Docker está corriendo
docker info >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Docker no esta corriendo
    echo.
    echo Por favor inicia Docker Desktop y ejecuta este script nuevamente
    pause
    exit /b 1
)

echo [OK] Docker esta corriendo
echo.

REM Levantar servicios
echo Levantando servicios (Backend + PostgreSQL + Adminer)...
docker-compose up -d --build

REM Esperar
echo.
echo Esperando que los servicios esten listos...
timeout /t 10 /nobreak >nul

REM Verificar estado
echo.
echo Estado de los servicios:
docker-compose ps

echo.
echo ================================================
echo   Servicios listos!
echo ================================================
echo.
echo   Backend API: http://localhost:8000
echo   Swagger Docs: http://localhost:8000/docs
echo   ReDoc: http://localhost:8000/redoc
echo   Adminer (DB): http://localhost:8080
echo.
echo Para ver logs: docker-compose logs -f
echo Para detener: docker-compose down
echo.
pause
