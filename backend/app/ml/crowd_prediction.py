from datetime import datetime


def predict_crowd() -> dict:
    return {
        "generatedAt": datetime.utcnow().isoformat(),
        "liveCrowd": 41,
        "bestVisitTime": "8:05 PM",
        "busyHours": [
            {"time": "9:00 AM", "crowd": 78, "confidence": 0.91},
            {"time": "1:10 PM", "crowd": 94, "confidence": 0.94},
            {"time": "7:25 PM", "crowd": 72, "confidence": 0.88}
        ],
        "heatmap": [
            {"time": "7 AM", "crowd": 36},
            {"time": "9 AM", "crowd": 78},
            {"time": "1 PM", "crowd": 94},
            {"time": "8 PM", "crowd": 48}
        ]
    }
