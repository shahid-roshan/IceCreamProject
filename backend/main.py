
from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Project paths
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "icecream_model.pkl"

# Load trained model
model = joblib.load(MODEL_PATH)

# Create FastAPI application
app = FastAPI(
    title="Ice Cream Revenue Prediction API",
    description="Predict ice cream revenue using temperature.",
    version="1.0.0"
)

# Allow frontend connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Input schema
class PredictionInput(BaseModel):
    temperature: float

# Home route
@app.get("/")
def home():
    return {
        "message": "Ice Cream Prediction API is running"
    }

# Prediction route
@app.post("/predict")
def predict(data: PredictionInput):
    input_data = pd.DataFrame({
        "Temperature": [data.temperature]
    })

    prediction = model.predict(input_data)

    return {
        "temperature": data.temperature,
        "predicted_revenue": round(float(prediction[0]), 2)
    }
