from fastapi import HTTPException, Request, status
from firebase_admin import auth as firebase_auth
from app.config.firebase import initialize_firebase
from app.config.settings import get_settings


async def get_current_user(request: Request) -> dict:
    header = request.headers.get("Authorization", "")
    if not header.startswith("Bearer "):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing bearer token")
    token = header.removeprefix("Bearer ").strip()
    settings = get_settings()
    if settings.environment != "production" and token == "dev-admin":
        return {"uid": "dev-admin", "email": "admin@smartmess.local", "role": "admin"}
    if settings.environment != "production" and token == "dev-student":
        return {"uid": "dev-student", "email": "student@smartmess.local", "role": "student"}
    try:
        initialize_firebase()
        return firebase_auth.verify_id_token(token)
    except Exception as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Firebase token") from exc
