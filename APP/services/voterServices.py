from sqlalchemy.orm import Session
from APP.Model.voter import Voter
from APP.Schema.voter import VoterCreate
from APP.Model.canditate import Candidate

def create_voter(DB: Session, voter: VoterCreate):
    #Crear un nuevo votante, retorna None si ya existe
    # Validar si ya existe como votante
    existing_voter = DB.query(Voter).filter(Voter.email == voter.email).first()
    if existing_voter:
        return None

    # Validar si ya existe como candidato (restricción cruzada)
    existing_candidate = DB.query(Candidate).filter(Candidate.name == voter.name).first()
    if existing_candidate:
        return None
    new_voter = Voter(name=voter.name, email=voter.email)
    DB.add(new_voter)
    DB.commit()
    DB.refresh(new_voter)
    return new_voter

def delete_voter(DB: Session, voter_id: int):
    ##Eliminar un votante por ID, retorna True si se eliminó, False si no existe
    voter = DB.query(Voter).filter(Voter.id == voter_id).first()
    if not voter:
        return False
    DB.delete(voter)
    DB.commit()
    return True

def get_voter_by_id(DB: Session, voter_id: int):
    """
    Obtener un votante por su ID.
    Retorna el objeto Voter si existe, o None si no se encuentra.
    """
    voter = DB.query(Voter).filter(Voter.id == voter_id).first()
    return voter