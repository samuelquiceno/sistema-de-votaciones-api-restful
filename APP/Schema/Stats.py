from pydantic import BaseModel
from typing import List

class TotalVotes(BaseModel):
    total_votes: int

class VotesPerCandidate(BaseModel):
    candidate: str
    votes: int
    percentage: float | None = None  # opcional, se calcula en stats_service

class VoteStatisticsResponse(BaseModel):
    total_votes: int
    votes_per_candidate: List[VotesPerCandidate]
    voters_who_voted: int
