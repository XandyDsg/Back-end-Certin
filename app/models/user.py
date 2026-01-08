from sqlalchemy import Column, Integer, String
from app.database.base import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)

    # perfil
    descricao = Column(String, default="")
    curso = Column(String, default="")
    instituicao = Column(String, default="")
    semestre = Column(String, default="")
    role = Column(String, default="aluno")  # aluno | professor
