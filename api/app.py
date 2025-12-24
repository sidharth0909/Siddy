from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
from pathlib import Path

app = FastAPI(title="Online Shoppers Purchase Prediction API")

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "final_model.joblib"

model = joblib.load(MODEL_PATH)

# Input schema (matches training features)
class SessionInput(BaseModel):
    Administrative: int
    Administrative_Duration: float
    Informational: int
    Informational_Duration: float
    ProductRelated: int
    ProductRelated_Duration: float
    BounceRates: float
    ExitRates: float
    PageValues: float
    SpecialDay: float
    Month: str
    OperatingSystems: int
    Browser: int
    Region: int
    TrafficType: int
    VisitorType: str
    Weekend: bool

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(data: SessionInput):
    X = pd.DataFrame([data.dict()])
    pred = int(model.predict(X)[0])

    return {
        "RevenuePrediction": pred,
        "Meaning": "Purchase" if pred == 1 else "No Purchase"
    }
