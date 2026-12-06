"""Create a demo ML model using synthetic data.

The generated data is illustrative only. It is NOT clinical data and the
resulting model must not be used for diagnosis or health decisions.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import joblib
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "model.joblib"

def main():
    rng = np.random.default_rng(42)
    n = 1800
    df = pd.DataFrame({
        "age": rng.integers(16,  thirty := 31, n),
        "gender": rng.choice(["Female", "Male", "Other", "Prefer not to say"], n),
        "country": rng.choice(["India", "Nepal", "USA", "UK", "Other"], n),
        "academic_level": rng.choice(["School", "Undergraduate", "Postgraduate", "Other"], n),
        "platform": rng.choice(["Instagram", "YouTube", "WhatsApp", "Snapchat", "Other"], n),
        "purpose": rng.choice(["Education", "Entertainment", "Communication", "News", "Other"], n),
        "screen_time": rng.uniform(0.5, 14, n),
        "unlocks": rng.integers(5, 250, n),
        "study_hours": rng.uniform(0, 12, n),
        "activity_hours": rng.uniform(0, 5, n),
        "sleep_hours": rng.uniform(2, 12, n),
        "stress": rng.choice(["Low", "Medium", "High", "Very High"], n),
    })
    stress_penalty = df["stress"].map({"Low": 0.0, "Medium": 0.8, "High": 1.7, "Very High": 2.5})
    score = (
        7.0
        + 0.25 * (df["sleep_hours"] - 7)
        - 0.22 * (df["screen_time"] - 4)
        - 0.15 * (df["unlocks"] / 50)
        - 0.28 * stress_penalty
        + 0.12 * df["activity_hours"]
        - 0.05 * np.maximum(df["study_hours"] - 7, 0)
        + rng.normal(0, 0.55, n)
    ).clip(0, 10)
    numeric = ["age", "screen_time", "unlocks", "study_hours", "activity_hours", "sleep_hours"]
    categorical = ["gender", "country", "academic_level", "platform", "purpose", "stress"]
    preprocess = ColumnTransformer([
        ("num", Pipeline([("imputer", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), numeric),
        ("cat", Pipeline([("imputer", SimpleImputer(strategy="most_frequent")),
                          ("encode", OneHotEncoder(handle_unknown="ignore"))]), categorical),
    ])
    model = Pipeline([
        ("preprocess", preprocess),
        ("regressor", RandomForestRegressor(n_estimators=160, random_state=42, min_samples_leaf=3)),
    ])
    model.fit(df[numeric + categorical], score)
    joblib.dump(model, MODEL_PATH)
    print(f"Demo model saved to {MODEL_PATH}")

if __name__ == "__main__":
    main()
