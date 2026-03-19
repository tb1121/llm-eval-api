from pydantic import BaseModel, Field


class EvaluationCreate(BaseModel):
    prompt: str = Field(..., min_length=1)
    response: str = Field(..., min_length=1)


class EvaluationResponse(BaseModel):
    id: int
    prompt: str
    response: str
    score: int
    notes: str

    class Config:
        from_attributes = True