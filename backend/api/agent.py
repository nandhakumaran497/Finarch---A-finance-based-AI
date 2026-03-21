# backend/api/agent.py
from fastapi import APIRouter
from ..agents.orchestrator import Orchestrator

router = APIRouter()

@router.get("/analyze/{transaction_id}")
def analyze_transaction(transaction_id: int):
    orchestrator = Orchestrator()
    result = orchestrator.analyze(transaction_id)
    return result
