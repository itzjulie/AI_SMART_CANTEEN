from fastapi import APIRouter, Depends
from app.controllers import admin_controller
from app.middleware.auth import get_current_user

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/summary")
async def summary(user: dict = Depends(get_current_user)):
    return {"requestedBy": user["uid"], **admin_controller.summary()}
