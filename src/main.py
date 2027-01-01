from database import Base, engine
from fastapi import FastAPI, HTTPException, Depends
import models, schemas
from sqlalchemy.orm import Session
from sqlalchemy import exc, select
from database import get_session

Base.metadata.create_all(engine)

app = FastAPI()

@app.post("/matches")
def create_match(match:schemas.MatchCreate, session: Session = Depends(get_session)):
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

@app.get("/matches", response_model=list[schemas.MatchRead])
def get_matches(session: Session = Depends(get_session)):
    stmt = select(models.Match)
    return session.scalars(stmt).all()

@app.patch("/matches/{match_id}")
def update_match_result(match_id: int, result: schemas.MatchResultUpdate, session: Session = Depends(get_session)):
    match = session.get(models.Match, match_id)
    if not match:
        raise HTTPException(status_code=404, detail="Match not found.")
    match.status = models.MatchStatus.FINISHED
    match.home_score = result.home_score
    match.away_score = result.away_score
    try:
        session.commit()
    except exc.SQLAlchemyError:
        session.rollback()
        raise HTTPException(status_code=500, detail="Failed to update match result.")

    return {"message": "Match result updated successfully."}
