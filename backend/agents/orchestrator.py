# backend/agents/orchestrator.py
from ..services.transaction_service import get_transaction_by_id
from .spending_agent import SpendingAgent
from ..services.scoring_service import calculate_score
from ..services.forecasting_service import forecast_future

class Orchestrator:
    def analyze(self, transaction_id: int):
        tx = get_transaction_by_id(transaction_id)
        if not tx:
            return {"error": "Transaction not found"}
        spending_agent = SpendingAgent()
        budget = spending_agent.recommend_budget([tx])
        score = calculate_score(tx)
        forecast = forecast_future([tx.amount])
        return {
            "transaction_id": transaction_id,
            "budget_recommendation": budget,
            "score": score,
            "forecast": forecast
        }
