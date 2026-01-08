from pydantic import BaseModel, EmailStr
from pydantic import ConfigDict

class LoginData(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class EventoResponse(BaseModel):
    id: int
    titulo: str
    descricao: str | None = None
    carga_horaria: int

    model_config = ConfigDict(from_attributes=True)
