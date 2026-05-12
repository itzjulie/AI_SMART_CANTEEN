from fastapi import APIRouter, Depends
from app.middleware.auth import get_current_user
from app.ml.recommendation_engine import generate_recommendations

router = APIRouter(prefix="/recommendations", tags=["recommendations"])


@router.get("")
async def recommendations(user: dict = Depends(get_current_user)):
    return {"items": generate_recommendations(user["uid"])}
