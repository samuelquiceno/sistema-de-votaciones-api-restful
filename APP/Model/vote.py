from sqlalchemy import Column, Integer, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from APP.core.DB import Base

class Vote(Base):
    __tablename__ = "votos"

    id = Column(Integer, primary_key=True, autoincrement=True, unique=True, index=True)
    voter_id = Column(Integer, ForeignKey("votantes.id", ondelete="CASCADE"), nullable=False)
    candidate_id = Column(Integer, ForeignKey("candidatos.id", ondelete="CASCADE"), nullable=False)

    voter = relationship("Voter", back_populates="votes")
    candidate = relationship("Candidate", back_populates="votes")

    __table_args__ = (
        UniqueConstraint("voter_id", name="uq_vote_voter"),
    )

