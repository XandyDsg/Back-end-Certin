from sqlalchemy.orm import Session
from app.models.inscricao import Inscricao

def criar_inscricao(db: Session, user_id: int, evento_id: int):
    inscricao = Inscricao(user_id=user_id, evento_id=evento_id)
    db.add(inscricao)
    db.commit()
    db.refresh(inscricao)
    return inscricao
