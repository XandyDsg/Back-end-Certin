from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.inscricao import InscricaoCreate, InscricaoResponse
from app.services.inscricao_services import criar_inscricao
from app.dependency import get_db, get_current_user

router = APIRouter(prefix="/inscricoes", tags=["Inscrições"])

@router.post("/", response_model=InscricaoResponse)
def inscrever(
    data: InscricaoCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return criar_inscricao(db, user.id, data.evento_id)
