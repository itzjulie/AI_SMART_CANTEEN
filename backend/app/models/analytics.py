from pydantic import BaseModel


class Metric(BaseModel):
    label: str
    value: str
    change: str


class Prediction(BaseModel):
    time: str
    crowd: int
    confidence: float
