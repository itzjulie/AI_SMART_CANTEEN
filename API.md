# API Documentation

Base URL: `http://localhost:8000/api`

Authentication: protected endpoints expect `Authorization: Bearer <firebase-id-token>`. In local development only, `dev-student` and `dev-admin` are accepted as mock bearer tokens.

## Auth

- `GET /auth/me` returns the decoded Firebase user.

## Bookings

- `POST /bookings`

```json
{
  "mealType": "Lunch",
  "quantity": 1,
  "slot": "12:45 PM",
  "preference": "Veg"
}
```

- `GET /bookings` lists current user's bookings.

## Analytics

- `GET /analytics/dashboard` returns admin and operations metrics.
- `GET /analytics/waste` returns waste analytics and item-level consumption.

## Recommendations

- `GET /recommendations` returns personalized AI meal recommendations.

## Predictions

- `GET /predictions/crowd` returns live and forecast crowd analytics.
- `GET /predictions/food` returns preparation quantity forecast.

## Admin

- `GET /admin/summary` returns admin command-center metrics.
