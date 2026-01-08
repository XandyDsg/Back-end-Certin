from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.certificate import Certificate
from app.schemas.Certificate import CertificateCreate, CertificateOut
from app.dependency import get_current_user

router = APIRouter(
    prefix="/certificates",
    tags=["Certificates"]
)

@router.get("/", response_model=list[CertificateOut])
def list_certificates(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return db.query(Certificate).filter(
        Certificate.user_id == user.id
    ).all()

@router.post("/", response_model=CertificateOut, status_code=status.HTTP_201_CREATED)
def create_certificate(
    data: CertificateCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    cert = Certificate(
        user_id=user.id,
        titulo=data.titulo,
        descricao=data.descricao,
        imagem=data.imagem,
        tags=data.tags
    )

    db.add(cert)
    db.commit()
    db.refresh(cert)
    return cert

@router.delete("/{certificate_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_certificate(
    certificate_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    cert = db.query(Certificate).filter(
        Certificate.id == certificate_id,
        Certificate.user_id == user.id
    ).first()

    if not cert:
        raise HTTPException(
            status_code=404,
            detail="Certificado não encontrado"
        )

    db.delete(cert)
    db.commit()
    
@router.get("/certificates/feed")
def feed(db: Session):
    return (
        db.query(Certificate)
        .order_by(Certificate.data.desc())
        .all()
    )
