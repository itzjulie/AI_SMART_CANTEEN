from app.services.admin_service import admin_summary


def summary() -> dict:
    return admin_summary()
