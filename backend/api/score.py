# backend/api/score.py
from fastapi import APIRouter
from pydantic import BaseModel
from ..services.scoring_service import calculate_score

router = APIRouter()

class ScoreRequest(BaseModel):
    description: str
    amount: float

class ScoreResponse(BaseModel):
    score: float

@router.post("/", response_model=ScoreResponse)
def get_score(request: ScoreRequest):
    score = calculate_score(request)
    return ScoreResponse(score=score)

