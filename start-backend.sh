#!/bin/bash

echo "🚀 Iniciando PokeAPI Backend con Docker..."
echo ""

# Verificar si Docker está corriendo
if ! docker info > /dev/null 2>&1; then
    echo "❌ Error: Docker no está corriendo"
    echo "👉 Por favor inicia Docker Desktop y vuelve a ejecutar este script"
    exit 1
fi

echo "✅ Docker está corriendo"
echo ""

# Levantar servicios
echo "📦 Levantando servicios (Backend + PostgreSQL + Adminer)..."
docker-compose up -d --build

# Esperar a que los servicios estén listos
echo ""
echo "⏳ Esperando que los servicios estén listos..."
sleep 10

# Verificar estado
echo ""
echo "📊 Estado de los servicios:"
docker-compose ps

echo ""
echo "✨ ¡Listo! Servicios disponibles en:"
echo "   🐍 Backend API: http://localhost:8000"
echo "   📚 Swagger Docs: http://localhost:8000/docs"
echo "   📖 ReDoc: http://localhost:8000/redoc"
echo "   🗄️  Adminer (DB): http://localhost:8080"
echo ""
echo "💡 Para ver logs: docker-compose logs -f"
echo "🛑 Para detener: docker-compose down"
