# backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import transactions, score, forecast, agent
from .db.database import engine, Base

# Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Finance-AI API")

# Allow all CORS origins (for development)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routers
app.include_router(transactions.router, prefix="/transactions", tags=["transactions"])
app.include_router(score.router, prefix="/score", tags=["score"])
app.include_router(forecast.router, prefix="/forecast", tags=["forecast"])
app.include_router(agent.router, prefix="/agent", tags=["agent"])
