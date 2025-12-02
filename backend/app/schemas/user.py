"""
Schemas Pydantic para validación de datos
"""
from typing import Optional, Any
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field


# Schemas para Usuario
class UserBase(BaseModel):
    """Base para Usuario"""
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50)
    full_name: Optional[str] = None
    phone: Optional[str] = Field(None, min_length=7, max_length=15)


class UserCreate(UserBase):
    """Schema para crear Usuario"""
    password: str = Field(..., min_length=6, max_length=100)


class UserUpdate(BaseModel):
    """Schema para actualizar Usuario"""
    email: Optional[EmailStr] = None
    username: Optional[str] = Field(None, min_length=3, max_length=50)
    full_name: Optional[str] = None
    password: Optional[str] = Field(None, min_length=6, max_length=100)
    is_active: Optional[bool] = None
    phone: Optional[str] = Field(None, min_length=7, max_length=15) 


class UserLogin(BaseModel):
    """Schema para login de Usuario"""
    username: str
    password: str
    
    





class UserInDB(UserBase):
    """Schema de Usuario en base de datos"""
    id: int
    is_active: bool
    is_superuser: bool
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class UserResponse(UserBase):
    """Schema de respuesta de Usuario (sin password)"""
    id: int
    is_active: bool
    is_superuser: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


# Schemas de respuesta genéricos
class APIResponse(BaseModel):
    """Schema para respuestas de API"""
    success: bool = True
    message: Optional[str] = None
    data: Optional[Any] = None


class PaginatedResponse(BaseModel):
    """Schema para respuestas paginadas"""
    total: int
    page: int
    size: int
    data: list
