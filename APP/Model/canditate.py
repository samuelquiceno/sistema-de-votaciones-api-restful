from sqlalchemy import Column, Integer, String, UniqueConstraint 
from sqlalchemy.orm import relationship
from APP.core.DB import Base

class Candidate(Base):
    __tablename__ = "candidatos"

    id = Column(Integer, primary_key=True, autoincrement=True, unique=True, index=True)
    name = Column(String(255), nullable=False)
    party = Column(String(255), nullable=True)

    # Contador de votos (columna entera)
    vote_count = Column(Integer, default=0, nullable=False)

    # Relación con la tabla Vote
    votes = relationship("Vote", back_populates="candidate", cascade="all, delete-orphan")

    __table_args__ = (
        UniqueConstraint("name", name="uq_candidate_name"),
    )

