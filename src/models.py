from datetime import datetime, timezone
from typing import Optional
from sqlalchemy import String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import  Mapped, mapped_column
from enum import StrEnum

from database import Base

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(unique=True)
    username: Mapped[str] = mapped_column(String(30), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(nullable=False)
    created_at: Mapped[datetime] = mapped_column(default=lambda: datetime.now(timezone.utc))

class MatchStatus(StrEnum):
    SCHEDULED = "scheduled"
    LIVE = "live"
    FINISHED = "finished"

class Match(Base):
    __tablename__ = "matches"
    __table_args__ = (UniqueConstraint("home_team", "away_team", "kickoff_time"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    home_team: Mapped[str]
    away_team: Mapped[str] 
    kickoff_time: Mapped[datetime]
    status: Mapped[MatchStatus] = mapped_column(default=MatchStatus.SCHEDULED)
    home_score: Mapped[Optional[int]] = mapped_column(default=None)
    away_score: Mapped[Optional[int]] = mapped_column(default=None)

class Prediction(Base):
    __tablename__ = "predictions"
    __table_args__ = (UniqueConstraint("user_id", "match_id"),)
   

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    match_id: Mapped[int] = mapped_column(ForeignKey("matches.id"))
    predicted_home_score: Mapped[int] 
    predicted_away_score: Mapped[int] 
    points: Mapped[Optional[int]] = mapped_column(default=None)
    created_at: Mapped[datetime] = mapped_column(default=lambda: datetime.now(timezone.utc))
    UniqueConstraint("user_id", "match_id", name="unique_user_match")


