from pydantic import BaseModel
from pydantic import ConfigDict

class InscricaoCreate(BaseModel):
    evento_id: int

class InscricaoResponse(InscricaoCreate):
    id: int

class EventoResponse(BaseModel):
    id: int
    titulo: str
    descricao: str | None = None
    carga_horaria: int

    model_config = ConfigDict(from_attributes=True)
