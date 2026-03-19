from sqlalchemy.orm import Session
from app.models import EvaluationResult
from app.schemas import EvaluationCreate


def score_response(prompt: str, response: str) -> tuple[int, str]:
    response_length = len(response.strip())

    if response_length < 20:
        return 2, "Response is very short and likely incomplete."
    if response_length < 60:
        return 5, "Response is moderate but may lack depth."
    return 8, "Response appears reasonably detailed."


def create_evaluation(db: Session, evaluation: EvaluationCreate) -> EvaluationResult:
    score, notes = score_response(evaluation.prompt, evaluation.response)

    db_eval = EvaluationResult(
        prompt=evaluation.prompt,
        response=evaluation.response,
        score=score,
        notes=notes,
    )
    db.add(db_eval)
    db.commit()
    db.refresh(db_eval)
    return db_eval


def get_all_evaluations(db: Session):
    return db.query(EvaluationResult).order_by(EvaluationResult.id.desc()).all()


def get_evaluation_by_id(db: Session, evaluation_id: int):
    return (
        db.query(EvaluationResult)
        .filter(EvaluationResult.id == evaluation_id)
        .first()
    )