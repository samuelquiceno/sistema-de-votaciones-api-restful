from pydantic import BaseModel

##a continuacion crearemos los DTO para que el ussuario no interactue directamente con el modelo de la base de datos

# DTO para crear un candidato
class CandidateCreate(BaseModel):
    name: str
    party: str

# DTO para leer un candidato (respuesta)
class CandidateRead(BaseModel):
    id: int
    name: str
    party: str

    class Config:
        from_attributes = True
