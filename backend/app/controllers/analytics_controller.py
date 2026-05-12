from app.services.analytics_service import dashboard_metrics, waste_analytics


def dashboard() -> dict:
    return dashboard_metrics()


def waste() -> dict:
    return waste_analytics()
