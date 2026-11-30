from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
import joblib

# Loading my trained model and its column order
model = joblib.load("models/matatu_fare_model.pkl")
columns = joblib.load("models/model_columns.pkl")

# Working out the valid options straight from the model columns
valid_routes = [c.replace("route_", "") for c in columns if c.startswith("route_")]
valid_days = [c.replace("day_", "") for c in columns if c.startswith("day_")]
valid_traffic = [c.replace("traffic_", "") for c in columns if c.startswith("traffic_")]

app = FastAPI(title="Matatu Fare Prediction API")

# Letting my web page call this API from the browser
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Trip(BaseModel):
    route: str
    distance_km: int
    hour_of_day: int
    day: str
    traffic: str

@app.get("/")
def home():
    return {"message": "Matatu Fare Prediction API is running"}

@app.post("/predict")
def predict_fare(trip: Trip):
    # Rejecting anything the model was never trained on
    if trip.route not in valid_routes:
        raise HTTPException(status_code=400, detail=f"Unknown route. Valid routes: {valid_routes}")
    if trip.day not in valid_days:
        raise HTTPException(status_code=400, detail=f"Unknown day. Valid days: {valid_days}")
    if trip.traffic not in valid_traffic:
        raise HTTPException(status_code=400, detail=f"Unknown traffic. Valid options: {valid_traffic}")

    new_df = pd.DataFrame([trip.dict()])
    encoded = pd.get_dummies(new_df)
    encoded = encoded.reindex(columns=columns, fill_value=0)

    prediction = model.predict(encoded)
    fare = round(float(prediction[0]))
    return {"predicted_fare_kes": fare}
