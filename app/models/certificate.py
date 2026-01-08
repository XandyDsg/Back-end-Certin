from sqlalchemy import Column, Integer, String, Text, Date, ForeignKey
from app.database import Base
from datetime import date
from sqlalchemy.orm import relationship

class Certificate(Base):
    __tablename__ = "certificates"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    titulo = Column(String, nullable=False)
    descricao = Column(Text)
    imagem = Column(Text)
    data = Column(Date)
    tags = Column(Text)

    user = relationship("User")
