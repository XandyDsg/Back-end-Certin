from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.session import SessionLocal
from app.models.certificado import Certificado

router = APIRouter(prefix="/validacao", tags=["Validação"])

@router.get("/{codigo}")
def validar_certificado(codigo: str, db: Session = Depends(SessionLocal)):
    cert = db.query(Certificado).filter(Certificado.codigo == codigo).first()
    return {"valido": bool(cert)}
