from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.session import SessionLocal
from app.services.auth_services import decode_token
from app.models.user import User

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(
    token: str = Depends(decode_token),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.id == token["sub"]).first()
    if not user:
        raise HTTPException(status_code=401, detail="Usuário não autenticado")
    return user
