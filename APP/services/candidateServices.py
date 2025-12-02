from sqlalchemy.orm import Session
from APP.Model.canditate import Candidate
from APP.Model.voter import Voter
from APP.Schema.candidate import CandidateCreate

def create_candidate(DB: Session, candidate: CandidateCreate):
    ##Crear un nuevo candidato, retorna None si ya existe un candidato igual
   # Validar si ya existe como candidato
    existing_candidate = DB.query(Candidate).filter(Candidate.name == candidate.name).first()
    if existing_candidate:
        return None

    # Validar si ya existe como votante (restricción cruzada)
    existing_voter = DB.query(Voter).filter(Voter.name == candidate.name).first()
    if existing_voter:
        return None
    new_candidate = Candidate(name=candidate.name, party=candidate.party)
    DB.add(new_candidate)
    DB.commit()
    DB.refresh(new_candidate)
    return new_candidate

def get_candidates(DB: Session):
    ##trae a todos los candidatos registrados
    return DB.query(Candidate).all()
