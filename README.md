# BETter

A football score prediction app for friends. Work in progress.

## Features

- Add matches (`POST /matches`), duplicates are rejected with `409 Conflict`
- List matches (`GET /matches`)
- Kickoff times are stored and returned in UTC
- Scoring logic: 3 points for the exact score, 1 for the correct outcome, 0 otherwise
- SQLAlchemy models for users, matches and predictions

## Tech stack

Python, FastAPI, SQLAlchemy, Pydantic, SQLite, pytest, uv

## Getting started

Requires [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/Sonet2/BETter.git
cd BETter
uv sync
uv run fastapi dev main.py
```

API docs: http://127.0.0.1:8000/docs

## Tests

```bash
uv run pytest
```

## Roadmap

- Setting match results
- Submitting predictions