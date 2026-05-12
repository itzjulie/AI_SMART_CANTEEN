from app.routes import admin, analytics, auth, bookings, predictions, recommendations

routers = [
    auth.router,
    bookings.router,
    analytics.router,
    recommendations.router,
    predictions.router,
    admin.router
]
