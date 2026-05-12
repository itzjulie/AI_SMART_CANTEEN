from datetime import datetime
from pydantic import BaseModel, Field


class BookingCreate(BaseModel):
    mealType: str
    quantity: int = Field(ge=1, le=10)
    slot: str
    preference: str


class Booking(BaseModel):
    id: str
    uid: str
    mealType: str
    quantity: int
    slot: str
    preference: str
    bookingTime: datetime
    qrCode: str
    status: str = "confirmed"
