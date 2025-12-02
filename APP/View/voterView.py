from APP.Schema.voter import VoterRead
from APP.Model.voter import Voter

def format_voter_response(voter: Voter) -> VoterRead:
    """Transforma un objeto Voter en un DTO VoterRead"""
    return VoterRead(
        id=voter.id,
        name=voter.name,
        email=voter.email,
        has_voted=voter.has_voted
    )
