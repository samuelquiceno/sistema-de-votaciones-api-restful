from APP.Schema.vote import VoteRead
from APP.Model.vote import Vote

def format_vote_response(vote: Vote) -> VoteRead:
    """Transforma un objeto Vote en un DTO VoteRead"""
    return VoteRead(
        id=vote.id,
        voter_id=vote.voter_id,
        candidate_id=vote.candidate_id
    )

def format_votes_list(votes: list[Vote]) -> list[VoteRead]:
    """Transforma una lista de votos en DTOs VoteRead"""
    return [format_vote_response(v) for v in votes]
