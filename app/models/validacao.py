from sqlalchemy import Column, Integer, String
from app.database.base import Base

class Validacao(Base):
    __tablename__ = "validacoes"

    id = Column(Integer, primary_key=True)
    codigo = Column(String, unique=True)
