from pydantic import BaseModel, Field, AwareDatetime, AfterValidator, model_validator
from typing import Annotated
from datetime import datetime, timezone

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
