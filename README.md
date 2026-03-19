# LLM Evaluation API

A small FastAPI backend project for evaluating LLM-style responses and storing results in SQLite.

## Features

- `POST /evaluate` to score and store a response
- `GET /results` to retrieve all stored evaluations
- `GET /results/{id}` to retrieve a specific evaluation
- Request validation with Pydantic
- SQLite persistence with SQLAlchemy

## Tech Stack

- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn

## Run Locally

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload