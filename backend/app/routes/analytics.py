from fastapi import APIRouter
from app.controllers import analytics_controller

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/dashboard")
async def dashboard():
    return analytics_controller.dashboard()


@router.get("/waste")
async def waste():
    return analytics_controller.waste()
