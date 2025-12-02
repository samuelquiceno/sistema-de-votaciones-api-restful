from fastapi import APIRouter, Depends,HTTPException ##importamos fastapi para mayor comodidad
from sqlalchemy.orm import Session
from APP.services.voterServices import create_voter, delete_voter, get_voter_by_id

from APP.core.DB import get_db
from APP.Schema.voter import VoterCreate, VoterRead
from APP.core.exceptions import VoterAlreadyExistsException,VoterNotFoundException
from APP.View.voterView import format_voter_response 

router = APIRouter(prefix="/voters", tags=["Voters"])

@router.post("/", response_model=VoterRead) ##agregamos ruta para registrar votantes

def register_voter(voter: VoterCreate, DB: Session = Depends(get_db)):##definimos la funcion para registrar votantes
  ##registramos al votante 
    result = create_voter(DB, voter)
    if not result:
        raise VoterAlreadyExistsException(voter.email)
    return format_voter_response(result) 


@router.delete("/{id}") ##usamos fastapi para crear los endpoints restfull
def remove_voter(id: int, DB: Session = Depends(get_db)):
    ##Eliminar un votante por id (debemos buscarlo primero antes de eliminar))
    voter = get_voter_by_id(DB, id)
    if not voter:
        raise VoterNotFoundException(id)
    delete_voter(DB, id)
    return {"message": "se ha eliminado el votante correctamente"}