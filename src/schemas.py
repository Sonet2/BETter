from pydantic import BaseModel, Field, AwareDatetime, AfterValidator, model_validator
from typing import Annotated
from datetime import datetime, timezone
from sqlalchemy.orm import Session
import models

def validate_kickoff_time(dt: AwareDatetime) -> AwareDatetime:
    if dt < datetime.now(timezone.utc):
        raise ValueError("Kickoff time must be in the future.")
    return dt.astimezone(timezone.utc)
NowOrFutureValidator = Annotated[AwareDatetime, AfterValidator(validate_kickoff_time)]

class MatchCreate(BaseModel):
    home_team: str = Field(min_length = 3, max_length = 50, description = "Name of the home team")
    away_team: str = Field(min_length = 3, max_length = 50, description = "Name of the away team")
    kickoff_time: NowOrFutureValidator

    @model_validator(mode="after")
    def check_teams(self):
        if self.home_team == self.away_team:
            raise ValueError("Home team and away team cannot be the same.")
        return self

def mark_as_utc(dt: datetime) -> datetime:
    return dt.replace(tzinfo=timezone.utc)

WithUTC = Annotated[datetime, AfterValidator(mark_as_utc)]
    

class MatchRead(BaseModel):
    model_config = {
        "from_attributes": True,
    }
    id: int
    home_team: str
    away_team: str
    kickoff_time: WithUTC
    status: models.MatchStatus
    home_score: int | None = None
    away_score: int | None = None


class MatchResultUpdate(BaseModel):
    home_score: int = Field(ge=0, description="Final score of the home team")
    away_score: int = Field(ge=0, description="Final score of the away team")

