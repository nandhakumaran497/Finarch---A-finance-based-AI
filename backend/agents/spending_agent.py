# backend/agents/spending_agent.py
class SpendingAgent:
    def recommend_budget(self, transactions):
        # Dummy logic: total spending plus 10% buffer
        total_spending = sum(tx.amount for tx in transactions)
        suggestion = total_spending * 1.1
        return {"suggested_budget": suggestion}
