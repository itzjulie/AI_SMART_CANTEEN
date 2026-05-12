from datetime import datetime
from uuid import uuid4
from app.config.firebase import firestore_client
from app.models.booking import BookingCreate


def create_booking(uid: str, payload: BookingCreate) -> dict:
    booking_id = str(uuid4())
    qr_code = f"SMARTMESS:{uid}:{booking_id}:{payload.mealType}:{payload.slot}"
    booking = {
        "id": booking_id,
        "uid": uid,
        "mealType": payload.mealType,
        "quantity": payload.quantity,
        "slot": payload.slot,
        "preference": payload.preference,
        "bookingTime": datetime.utcnow(),
        "qrCode": qr_code,
        "status": "confirmed"
    }
    firestore_client().collection("bookings").document(booking_id).set(booking)
    return booking


def list_bookings(uid: str) -> list[dict]:
    docs = firestore_client().collection("bookings").where("uid", "==", uid).stream()
    return [doc.to_dict() for doc in docs]
