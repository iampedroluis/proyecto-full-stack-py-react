"""
Endpoints de Usuarios
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.user import (
    APIResponse,
    UserCreate,
    UserUpdate,
    UserResponse,
    PaginatedResponse,
    UserLogin
)
from app.models.user import User
from app.core.security import get_password_hash, verify_password

router = APIRouter()


@router.post("/users", response_model=APIResponse, status_code=status.HTTP_201_CREATED)
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    """Crea un nuevo usuario"""
    # Verificar si el email ya existe
    db_user = db.query(User).filter(User.email == user.email).first()
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El email ya está registrado"
        )
    
    # Verificar si el username ya existe
    db_user = db.query(User).filter(User.username == user.username).first()
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El nombre de usuario ya está en uso"
        )
    
    # Crear usuario con contraseña hasheada
    hashed_password = get_password_hash(user.password)
    db_user = User(
        email=user.email,
        username=user.username,
        full_name=user.full_name,
        hashed_password=hashed_password
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return APIResponse(
        success=True,
        message="Usuario creado exitosamente",
        data=UserResponse.model_validate(db_user)
    )


@router.get("/users", response_model=APIResponse)
def get_users(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Obtiene lista de usuarios con paginación"""
    total = db.query(User).count()
    users = db.query(User).offset(skip).limit(limit).all()
    
    return APIResponse(
        success=True,
        data=PaginatedResponse(
            total=total,
            page=skip // limit + 1,
            size=len(users),
            data=[UserResponse.model_validate(user) for user in users]
        )
    )


@router.get("/users/{user_id}", response_model=APIResponse)
def get_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    """Obtiene un usuario por ID"""
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    
    return APIResponse(
        success=True,
        data=UserResponse.model_validate(user)
    )


@router.get("/users/username/{username}", response_model=APIResponse)
def get_user_by_username(
    username: str,
    db: Session = Depends(get_db)
):
    """Obtiene un usuario por nombre de usuario"""
    user = db.query(User).filter(User.username == username).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    
    return APIResponse(
        success=True,
        data=UserResponse.model_validate(user)
    )


@router.put("/users/{user_id}", response_model=APIResponse)
def update_user(
    user_id: int,
    user_update: UserUpdate,
    db: Session = Depends(get_db)
):
    """Actualiza un usuario"""
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    
    # Actualizar campos si se proporcionan
    update_data = user_update.model_dump(exclude_unset=True)
    
    # Si se actualiza el email, verificar que no exista
    if "email" in update_data and update_data["email"] != user.email:
        existing = db.query(User).filter(User.email == update_data["email"]).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El email ya está en uso"
            )
    
    # Si se actualiza el username, verificar que no exista
    if "username" in update_data and update_data["username"] != user.username:
        existing = db.query(User).filter(User.username == update_data["username"]).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El nombre de usuario ya está en uso"
            )
    
    # Si se actualiza la contraseña, hashearla
    if "password" in update_data:
        update_data["hashed_password"] = get_password_hash(update_data.pop("password"))
    
    # Actualizar usuario
    for field, value in update_data.items():
        setattr(user, field, value)
    
    db.commit()
    db.refresh(user)
    
    return APIResponse(
        success=True,
        message="Usuario actualizado exitosamente",
        data=UserResponse.model_validate(user)
    )


@router.delete("/users/{user_id}", response_model=APIResponse)
def delete_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    """Elimina un usuario"""
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    
    db.delete(user)
    db.commit()
    
    return APIResponse(
        success=True,
        message=f"Usuario {user.username} eliminado exitosamente"
    )


@router.post("/users/verify-password", response_model=APIResponse)
def verify_user_password(
    username: str,
    password: str,
    db: Session = Depends(get_db)
):
    """Verifica la contraseña de un usuario"""
    user = db.query(User).filter(User.username == username).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    
    is_valid = verify_password(password, user.hashed_password)
    
    return APIResponse(
        success=True,
        data={
            "valid": is_valid,
            "user": UserResponse.model_validate(user) if is_valid else None
        }
    )


@router.post("/login", response_model=APIResponse)
def login(
    credentials: UserLogin,  # ← Importa UserLogin del schema
    db: Session = Depends(get_db)
):
    """Endpoint de login"""
    # Paso 1: verificar si el usuario existe
    user = db.query(User).filter(User.username == credentials.username).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas"
        )
    
    # Paso 2: verificar si el usuario está activo
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario inactivo"
        )
        
    # Paso 3: verificar la contraseña
    
    if not verify_password(credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas"
        )
        
    
    # Paso 4: si todo está OK, retornar los datos del usuario
    return APIResponse(
        success=True,
        message= "Login exitoso",
        data = UserResponse.model_validate(user)
    )
        
    