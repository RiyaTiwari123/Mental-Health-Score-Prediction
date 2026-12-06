from pathlib import Path
from typing import Literal
import joblib
import pandas as pd
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model.joblib"

app = FastAPI(
    title="Mental Health Score Demo API",
    description="An educational wellness-indicator demo. Not a diagnosis or medical assessment.",
    version="1.0.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For production, replace * with your frontend domain.
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = joblib.load(MODEL_PATH) if MODEL_PATH.exists() else None

class PredictionInput(BaseModel):
    age: int = Field(ge=10, le=100)
    gender: str
    country: str
    academic_level: str
    platform: str
    purpose: str
    screen_time: float = Field(ge=0, le=24)
    unlocks: int = Field(ge=0, le=2000)
    study_hours: float = Field(ge=0, le=24)
    activity_hours: float = Field(ge=0, le=24)
    sleep_hours: float = Field(ge=0, le=24)
    stress: Literal["Low", "Medium", "High", "Very High"]

@app.get("/")
def home():
    return {"status": "ok", "message": "Mental Health Score Demo API is running."}

@app.post("/predict")
def predict(data: PredictionInput):
    if model is None:
        return {"error": "Model file not found. Run: python backend/train_model.py"}
    row = pd.DataFrame([data.model_dump()])
    score = float(model.predict(row)[0])
    score = round(max(0.0, min(10.0, score)), 1)
    if score >= 7:
        label = "Positive range"
    elif score >= 4:
        label = "Moderate range"
    else:
        label = "Needs attention"
    return {
        "success": True,
        "predicted_score": score,
        "range": label,
        "note": "This is an experimental estimate from synthetic demo data, not a diagnosis."
    }
