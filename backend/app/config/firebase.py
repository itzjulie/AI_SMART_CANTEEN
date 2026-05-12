import json
import firebase_admin
from firebase_admin import credentials, firestore, storage
from app.config.settings import get_settings

_FIREBASE_AVAILABLE = False


def initialize_firebase() -> None:
    global _FIREBASE_AVAILABLE
    if firebase_admin._apps:
        _FIREBASE_AVAILABLE = True
        return
    settings = get_settings()
    try:
        if settings.firebase_service_account_json:
            cert = credentials.Certificate(json.loads(settings.firebase_service_account_json))
            firebase_admin.initialize_app(cert, {"storageBucket": f"{settings.firebase_project_id}.appspot.com"})
        else:
            firebase_admin.initialize_app()
        _FIREBASE_AVAILABLE = True
    except Exception:
        if settings.environment == "production":
            raise
        _FIREBASE_AVAILABLE = False


def firestore_client():
    initialize_firebase()
    if not _FIREBASE_AVAILABLE:
        raise RuntimeError("Firebase is not configured. Set FIREBASE_SERVICE_ACCOUNT_JSON.")
    return firestore.client()


def storage_bucket():
    initialize_firebase()
    if not _FIREBASE_AVAILABLE:
        raise RuntimeError("Firebase is not configured. Set FIREBASE_SERVICE_ACCOUNT_JSON.")
    return storage.bucket()
