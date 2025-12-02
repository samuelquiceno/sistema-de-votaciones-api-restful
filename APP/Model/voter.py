# app/models/voter.py
from sqlalchemy import Column, Integer, String, Boolean, UniqueConstraint
from sqlalchemy.orm import relationship
from APP.core.DB import Base

class Voter(Base):
    __tablename__ = "votantes"

    id = Column(Integer, primary_key=True, autoincrement=True, unique=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False, unique=True, index=True)
    has_voted = Column(Boolean, nullable=False, default=False)

    votes = relationship("Vote", back_populates="voter" , cascade="all, delete-orphan")

    __table_args__ = (
        UniqueConstraint("email", name="uq_voter_email"),
    )
