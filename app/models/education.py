from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class Education(Base):
    __tablename__ = "educations"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    curso = Column(String)
    instituicao = Column(String)
    ano = Column(String)
