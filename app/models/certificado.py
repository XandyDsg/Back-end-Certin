from sqlalchemy import Column, Integer, ForeignKey, String
from app.database.base import Base

class Certificado(Base):
    __tablename__ = "certificados"

    id = Column(Integer, primary_key=True)
    inscricao_id = Column(Integer, ForeignKey("inscricoes.id"))
    codigo = Column(String, unique=True)
