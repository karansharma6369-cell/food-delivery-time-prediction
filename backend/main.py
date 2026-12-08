
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from pathlib import Path
import pandas as pd
import joblib

app = FastAPI(title="Food Delivery Time Prediction API")

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"
MODEL_PATH = Path(__file__).resolve().parent / "delivery_model.pkl"

# Load trained pipeline
model = joblib.load(MODEL_PATH)


# Input schema
class DeliveryInput(BaseModel):
    Distance_km: float
    Weather: str
    Traffic_Level: str
    Time_of_Day: str
    Vehicle_Type: str
    Preparation_Time_min: float
    Courier_Experience_yrs: int


# Prediction endpoint
@app.post("/predict")
def predict_delivery(data: DeliveryInput):

    input_data = pd.DataFrame([{
        "Distance_km": data.Distance_km,
        "Weather": data.Weather,
        "Traffic_Level": data.Traffic_Level,
        "Time_of_Day": data.Time_of_Day,
        "Vehicle_Type": data.Vehicle_Type,
        "Preparation_Time_min": data.Preparation_Time_min,
        "Courier_Experience_yrs": data.Courier_Experience_yrs
    }])

    prediction = model.predict(input_data)[0]

    return {
        "predicted_delivery_time": round(float(prediction), 2),
        "unit": "minutes"
    }


# Serve frontend
STATIC_DIR = BASE_DIR / "public" / "static"

app.mount(
    "/static",
    StaticFiles(directory=STATIC_DIR),
    name="static"
)

@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")
