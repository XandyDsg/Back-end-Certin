from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.certificado import CertificadoResponse
from app.services.certificado_services import gerar_certificado
from app.dependency import get_db, get_current_user

router = APIRouter(prefix="/certificados", tags=["Certificados"])

@router.post("/{inscricao_id}", response_model=CertificadoResponse)
def criar(
    inscricao_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return gerar_certificado(db, inscricao_id)
