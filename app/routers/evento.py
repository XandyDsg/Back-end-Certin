from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.evento import EventoCreate, EventoResponse
from app.services.evento_services import create_evento, list_eventos
from app.dependency import get_db, get_current_user, get_current_professor

router = APIRouter(prefix="/eventos", tags=["Eventos"])

@router.post("/", response_model=EventoResponse)
def criar_evento(
    evento: EventoCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return create_evento(db, evento)

@router.get("/", response_model=list[EventoResponse])
def listar_eventos(db: Session = Depends(get_db)):
    return list_eventos(db)

@router.post("/", response_model=EventoResponse)
def criar_evento(
    evento: EventoCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_professor)
):
    return create_evento(db, evento)
