from app.models.booking import BookingCreate
from app.services.booking_service import create_booking, list_bookings


def create(uid: str, payload: BookingCreate) -> dict:
    return create_booking(uid, payload)


def list_for_user(uid: str) -> list[dict]:
    return list_bookings(uid)
