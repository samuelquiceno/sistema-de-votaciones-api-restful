from sqlalchemy.orm import Session
from sqlalchemy import func
from APP.Model.vote import Vote
from APP.Model.canditate import Candidate

from APP.Model.voter import Voter

def get_vote_count(DB: Session):
    ##Total de votos emitidos
    return DB.query(func.count(Vote.id)).scalar()

def get_votes_per_candidate(DB: Session):
    #3Total de votos por candidato
    results = (
        DB.query(Candidate.name, func.count(Vote.id))
        .join(Vote, Candidate.id == Vote.candidate_id) ##creamos la consulta con join
        .group_by(Candidate.name)
        .all()
    )
    return [{"candidate": name, "votes": votes} for name, votes in results]

def get_voters_who_voted(DB: Session):
    ##Total de votantes que han votado
    return DB.query(func.count(Voter.id)).filter(Voter.has_voted == True).scalar()

def get_vote_statistics(DB: Session):
    ##Estadísticas completas de la votación
    total_votes = get_vote_count(DB)
    votes_per_candidate = get_votes_per_candidate(DB)
    voters_who_voted = get_voters_who_voted(DB)
    stats = []
    for item in votes_per_candidate:
        percentage = (item["votes"] / total_votes * 100) if total_votes > 0 else 0
        stats.append({
            "candidate": item["candidate"],
            "votes": item["votes"],
            "percentage": round(percentage, 2)
        })

    return {
        "total_votes": total_votes,
        "votes_per_candidate": stats,
        "voters_who_voted": voters_who_voted
    }
