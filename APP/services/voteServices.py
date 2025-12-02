from sqlalchemy.orm import Session
from APP.Model.vote import Vote
from APP.Model.voter import Voter
from APP.Model.canditate import Candidate
from APP.Schema.vote import VoteCreate



def create_vote(DB: Session, vote: VoteCreate):
    """Registrar un voto, retorna indicadores si hay error"""
    voter = DB.query(Voter).filter(Voter.id == vote.voter_id).first()
    if not voter:
        return "voter_not_found"

    candidate = DB.query(Candidate).filter(Candidate.id == vote.candidate_id).first()
    if not candidate:
        return "candidate_not_found"

    if voter.has_voted:
        return "already_voted"

    # Crear el voto
    new_vote = Vote(voter_id=vote.voter_id, candidate_id=vote.candidate_id)
    DB.add(new_vote)

    # Actualizar estado del votante
    voter.has_voted = True

    # Incrementar votos del candidato
    candidate.vote_count += 1
    DB.commit()
    DB.refresh(new_vote)
    return new_vote

def get_votes(DB: Session):
    """Obtener todos los votos emitidos"""
    return DB.query(Vote).all()
