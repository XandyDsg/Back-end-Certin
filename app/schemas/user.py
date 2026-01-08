from pydantic import BaseModel

class UserOut(BaseModel):
    id: int
    nome: str
    email: str
    descricao: str | None = ""
    curso: str | None = ""
    instituicao: str | None = ""
    semestre: str | None = ""
    role: str

    model_config = {
        "from_attributes": True
    }


class UserUpdate(BaseModel):
    descricao: str | None = ""
    curso: str | None = ""
    instituicao: str | None = ""
    semestre: str | None = ""
