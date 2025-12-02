from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from APP.core.DB import get_db
from APP.Schema.vote import VoteCreate, VoteRead
from APP.services.voteServices import create_vote, get_votes
from APP.services.Stats import get_vote_statistics
from APP.core.exceptions import VoterNotFoundException, CandidateNotFoundException, AlreadyVotedException
from APP.View.voteView import format_vote_response,format_votes_list
from APP.View.statsView import format_statistics_response  
router = APIRouter(prefix="/votes", tags=["Votes"])

@router.post("/", response_model=VoteRead)
def register_vote(vote: VoteCreate, DB: Session = Depends(get_db)):
    """Emitir un voto"""
    result = create_vote(DB, vote)
    if result == "voter_not_found":
        raise VoterNotFoundException(vote.voter_id)
    elif result == "candidate_not_found":
        raise CandidateNotFoundException(vote.candidate_id)
    elif result == "already_voted":
        raise AlreadyVotedException(vote.voter_id)
    return format_vote_response(result)

@router.get("/", response_model=list[VoteRead])
def list_votes(DB: Session = Depends(get_db)):
    """Obtener todos los votos emitidos"""
    votes = get_votes(DB)
    return format_votes_list(votes) 

@router.get("/statistics")
def vote_statistics(DB: Session = Depends(get_db)):
    
    stats = get_vote_statistics(DB)
    return format_statistics_response(  
        stats["total_votes"],
        stats["votes_per_candidate"],
        stats["voters_who_voted"]
    )
