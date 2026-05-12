from fastapi import APIRouter
from app.ml.crowd_prediction import predict_crowd
from app.ml.food_forecasting import forecast_food_quantity

router = APIRouter(prefix="/predictions", tags=["predictions"])


@router.get("/crowd")
async def crowd_prediction():
    return predict_crowd()


@router.get("/food")
async def food_prediction():
    return forecast_food_quantity()
