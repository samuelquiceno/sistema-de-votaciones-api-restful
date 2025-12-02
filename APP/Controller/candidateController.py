from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from APP.core.DB import get_db
from APP.Schema.candidate import CandidateCreate, CandidateRead
from APP.services.candidateServices import create_candidate, get_candidates
from APP.core.exceptions import CandidateAlreadyExistsException
from APP.View.candidateView import format_candidate_response, format_candidates_list
router = APIRouter(prefix="/candidates", tags=["Candidates"])


@router.post("/", response_model=CandidateRead) ##usamos fastapi para crear los endpoints restfull
def register_candidate(candidate: CandidateCreate, DB: Session = Depends(get_db)):
    ##agregamos  un nuevo candidato
    result = create_candidate(DB, candidate)
    if not result:
        raise CandidateAlreadyExistsException(candidate.name)
    return format_candidate_response(result)


@router.get("/", response_model=list[CandidateRead])
def list_candidates(DB: Session = Depends(get_db)):
    candidates = get_candidates(DB)
    return format_candidates_list(candidates) 
