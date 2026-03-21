# backend/services/forecasting_service.py
def forecast_future(history):
    # Simple forecasting: continue trend by difference between last two points
    if len(history) < 2:
        return history
    last = history[-1]
    second_last = history[-2]
    diff = last - second_last
    forecast = [last + diff]
    return forecast
