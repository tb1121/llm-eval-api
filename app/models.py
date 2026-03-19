from sqlalchemy import Column, Integer, String, Text
from app.database import Base


class EvaluationResult(Base):
    __tablename__ = "evaluation_results"

    id = Column(Integer, primary_key=True, index=True)
    prompt = Column(Text, nullable=False)
    response = Column(Text, nullable=False)
    score = Column(Integer, nullable=False)
    notes = Column(String, nullable=False)