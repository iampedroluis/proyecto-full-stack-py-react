"""
Aplicación principal FastAPI con SQLAlchemy
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.v1.api import api_router
from app.db.session import engine, Base

# Crear tablas automáticamente con SQLAlchemy
Base.metadata.create_all(bind=engine)

# Crear aplicación
app = FastAPI(
    title=settings.PROJECT_NAME,
    description="API REST con FastAPI, SQLAlchemy y PostgreSQL",
    version="2.0.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Endpoint raíz"""
    return {
        "success": True,
        "message": "🚀 API Backend with FastAPI + PostgreSQL + SQLAlchemy",
        "version": "2.0.0",
        "docs": "/docs",
        "redoc": "/redoc",
        "api": settings.API_V1_STR,
        "features": ["User Management", "SQLAlchemy ORM", "PostgreSQL"],
    }


@app.get("/health")
async def health():
    """Health check"""
    return {"status": "healthy", "service": settings.PROJECT_NAME}


# Incluir routers
app.include_router(api_router, prefix=settings.API_V1_STR)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=settings.DEBUG)
