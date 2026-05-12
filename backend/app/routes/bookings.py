from fastapi import APIRouter, Depends
from app.controllers import booking_controller
from app.middleware.auth import get_current_user
from app.models.booking import BookingCreate

router = APIRouter(prefix="/bookings", tags=["bookings"])


@router.post("")
async def create_booking(payload: BookingCreate, user: dict = Depends(get_current_user)):
    return booking_controller.create(user["uid"], payload)


@router.get("")
async def bookings(user: dict = Depends(get_current_user)):
    return booking_controller.list_for_user(user["uid"])
