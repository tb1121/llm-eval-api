from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app import crud, schemas

Base.metadata.create_all(bind=engine)

app = FastAPI(title="LLM Evaluation API")


@app.get("/")
def read_root():
    return {"message": "LLM Evaluation API is running"}


@app.post("/evaluate", response_model=schemas.EvaluationResponse)
def evaluate_response(
    evaluation: schemas.EvaluationCreate,
    db: Session = Depends(get_db),
):
    return crud.create_evaluation(db, evaluation)


@app.get("/results", response_model=list[schemas.EvaluationResponse])
def get_results(db: Session = Depends(get_db)):
    return crud.get_all_evaluations(db)


@app.get("/results/{evaluation_id}", response_model=schemas.EvaluationResponse)
def get_result(evaluation_id: int, db: Session = Depends(get_db)):
    result = crud.get_evaluation_by_id(db, evaluation_id)
    if not result:
        raise HTTPException(status_code=404, detail="Evaluation not found")
    return result