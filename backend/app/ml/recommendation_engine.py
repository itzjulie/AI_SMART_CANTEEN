def generate_recommendations(uid: str) -> list[dict]:
    return [
        {
            "id": "rec-high-protein",
            "title": "High-protein lunch",
            "description": "Paneer millet bowl with dal raises protein without increasing queue load.",
            "calories": 690,
            "score": 94,
            "reason": f"Matched nutrition and booking pattern for {uid}."
        },
        {
            "id": "rec-rush-avoidance",
            "title": "Low-rush dinner slot",
            "description": "Visit at 8:05 PM for shorter queues and reward eligibility.",
            "calories": 610,
            "score": 89,
            "reason": "Crowd model predicts 36% lower wait time."
        }
    ]
