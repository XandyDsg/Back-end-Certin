from pydantic import BaseModel
from pydantic import ConfigDict

class EventoCreate(BaseModel):
    titulo: str
    descricao: str | None = None
    carga_horaria: int

class EventoResponse(EventoCreate):
    id: int

class EventoResponse(BaseModel):
    id: int
    titulo: str
    descricao: str | None = None
    carga_horaria: int

    model_config = ConfigDict(from_attributes=True)
