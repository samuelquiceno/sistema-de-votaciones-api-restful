from APP.Schema.candidate import CandidateRead
from APP.Model.canditate import Candidate

def format_candidate_response(candidate: Candidate) -> CandidateRead:
    """Transforma un objeto Candidate en un DTO CandidateRead"""
    return CandidateRead(
        id=candidate.id,
        name=candidate.name,
        party=candidate.party
    )

def format_candidates_list(candidates: list[Candidate]) -> list[CandidateRead]:
    """Transforma una lista de candidatos en DTOs CandidateRead"""
    return [format_candidate_response(c) for c in candidates]
