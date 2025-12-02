from fastapi import HTTPException, status

##automatizamos los erres posibles que pueden surgir 

class VoterAlreadyExistsException(HTTPException):
    def __init__(self, email: str):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"El votante con correo '{email}' esta actualmente registrado."
        )


class CandidateAlreadyExistsException(HTTPException):
    def __init__(self, name: str):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"El candidato con nombre'{name}' ya se ecnuentra registrado."
        )


class VoterNotFoundException(HTTPException):
    def __init__(self, voter_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No se encontró el votante con id {voter_id}. asegurese de que no sea un error"
        )


class CandidateNotFoundException(HTTPException):
    def __init__(self, candidate_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No se encontró el candidato con id {candidate_id} asegurese de que no sea un error."
        )


class AlreadyVotedException(HTTPException):
    def __init__(self, voter_id: int):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"El votante con id {voter_id} ya ha votado, gracias por participar."
        )
