from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class Language(Base):
    __tablename__ = "languages"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    idioma = Column(String)
    nivel = Column(String)
