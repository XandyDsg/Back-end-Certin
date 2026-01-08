import uuid
from sqlalchemy.orm import Session
from app.models.certificado import Certificado

def gerar_certificado(db: Session, inscricao_id: int):
    cert = Certificado(
        inscricao_id=inscricao_id,
        codigo=str(uuid.uuid4())
    )
    db.add(cert)
    db.commit()
    db.refresh(cert)
    return cert
