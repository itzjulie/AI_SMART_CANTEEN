from app.ml.food_forecasting import forecast_food_quantity
from app.ml.waste_prediction import predict_waste


def dashboard_metrics() -> dict:
    return {
        "metrics": [
            {"label": "Total bookings", "value": "1,284", "change": "+18%"},
            {"label": "Waste reduced", "value": "28%", "change": "month over month"},
            {"label": "Efficiency score", "value": "91", "change": "high confidence"}
        ],
        "forecast": forecast_food_quantity()
    }


def waste_analytics() -> dict:
    return predict_waste()
