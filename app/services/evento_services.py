from sqlalchemy.orm import Session
from app.models.evento import Evento
from app.schemas.evento import EventoCreate

def create_evento(db: Session, evento: EventoCreate):
    db_evento = Evento(**evento.dict())
    db.add(db_evento)
    db.commit()
    db.refresh(db_evento)
    return db_evento

def list_eventos(db: Session):
    return db.query(Evento).all()
