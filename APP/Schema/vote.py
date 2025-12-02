from pydantic import BaseModel
##a continuacion crearemos los DTO para que el ussuario no interactue directamente con el modelo de la base de datos

# DTO para crear un voto
class VoteCreate(BaseModel):
    voter_id: int
    candidate_id: int

# DTO para leer un voto 
class VoteRead(BaseModel):
    id: int
    voter_id: int
    candidate_id: int

    class Config:
       from_attributes = True
