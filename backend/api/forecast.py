# backend/api/forecast.py
from fastapi import APIRouter
from pydantic import BaseModel
from ..services.forecasting_service import forecast_future

router = APIRouter()

class ForecastRequest(BaseModel):
    history: list[float]

class ForecastResponse(BaseModel):
    forecast: list[float]

@router.post("/", response_model=ForecastResponse)
def get_forecast(request: ForecastRequest):
    forecast = forecast_future(request.history)
    return ForecastResponse(forecast=forecast)
