from sqlalchemy import Column, Integer, String
from app.database.base import Base

class Evento(Base):
    __tablename__ = "eventos"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String, nullable=False)
    descricao = Column(String)
    carga_horaria = Column(Integer, nullable=False)
