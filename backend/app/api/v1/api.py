"""
Router principal de API v1
"""

from fastapi import APIRouter
from app.api.v1.endpoints import users

api_router = APIRouter()

# Incluir routers de endpoints
api_router.include_router(users.router, tags=["users"])
