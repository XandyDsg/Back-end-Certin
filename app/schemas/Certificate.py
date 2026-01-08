from pydantic import BaseModel
from datetime import date
from typing import Optional

class CertificateCreate(BaseModel):
    titulo: str
    descricao: Optional[str] = ""
    imagem: Optional[str] = None
    tags: Optional[str] = ""

class CertificateOut(CertificateCreate):
    id: int
    data: date

    class Config:
        orm_mode = True
