from database import Base, engine
from fastapi import FastAPI, HTTPException
import models, schemas
from sqlalchemy.orm import Session
from sqlalchemy import exc

Base.metadata.create_all(engine)

app = FastAPI()

@app.post("/matches")
def create_match(match:schemas.MatchCreate):
    with Session(engine) as session:
        new_match = models.Match(
            home_team=match.home_team,
            away_team=match.away_team,
            kickoff_time=match.kickoff_time
        )
        try:
            session.add(new_match)
            session.commit()
        except exc.IntegrityError:
            session.rollback()
            raise HTTPException(status_code=409, detail="Match already exists.")
    return {"message": "Match created successfully."}
