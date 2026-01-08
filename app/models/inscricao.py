from sqlalchemy import Column, Integer, ForeignKey
from app.database.base import Base

class Inscricao(Base):
    __tablename__ = "inscricoes"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    evento_id = Column(Integer, ForeignKey("eventos.id"))
