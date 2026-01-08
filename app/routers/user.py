from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List

from app.models.user import User
from app.schemas.user import UserResponse
from app.dependency import get_db, get_current_user
from app.schemas.user import UserUpdate


router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/", response_model=List[UserResponse])
def listar_usuarios(
    q: str | None = Query(default=None, description="Busca por nome ou email"),
    role: str | None = Query(default=None, description="Filtro por role"),
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    query = db.query(User)

    if q:
        query = query.filter(
            (User.name.ilike(f"%{q}%")) |
            (User.email.ilike(f"%{q}%"))
        )

    if role:
        query = query.filter(User.role == role)

    return query.all()

@router.get("/")
def buscar_usuarios(
    q: str | None = None,
    role: str | None = None,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    query = db.query(User)

    # Aluno só vê professores
    if user.role == "aluno":
        query = query.filter(User.role == "professor")

    if q:
        query = query.filter(
            User.name.ilike(f"%{q}%") |
            User.email.ilike(f"%{q}%")
        )

    if role:
        query = query.filter(User.role == role)

    return query.all()

@router.get("/me")
def get_me(user=Depends(get_current_user)):
    return user

@router.put("/me")
def update_profile(data: UserUpdate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    for key, value in data.dict(exclude_unset=True).items():
        setattr(user, key, value)
    db.commit()
    return user
