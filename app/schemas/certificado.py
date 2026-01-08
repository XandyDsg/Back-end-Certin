from pydantic import BaseModel
from pydantic import ConfigDict

class CertificadoResponse(BaseModel):
    id: int
    codigo: str


class EventoResponse(BaseModel):
    id: int
    titulo: str
    descricao: str | None = None
    carga_horaria: int

    model_config = ConfigDict(from_attributes=True)

