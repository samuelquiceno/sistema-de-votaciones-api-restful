from pydantic import BaseModel, EmailStr

##a continuacion crearemos los DTO para que el ussuario no interactue directamente con el modelo de la base de datos

# DTO para crear un votante
class VoterCreate(BaseModel):
    name: str
    email: EmailStr

# DTO get votante
class VoterRead(BaseModel):
    id: int
    name: str
    email: EmailStr
    has_voted: bool

    class Config:
        from_attributes = True
