from datetime import datetime
from pydantic import BaseModel, EmailStr


class UserProfile(BaseModel):
    uid: str
    name: str
    email: EmailStr
    role: str = "student"
    hostel: str
    tokenBalance: int = 0
    createdAt: datetime | None = None
