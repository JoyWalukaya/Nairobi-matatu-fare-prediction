from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

# Loading my trained model and its column order
model = joblib.load("models/matatu_fare_model.pkl")
columns = joblib.load("models/model_columns.pkl")

# Creating the API
app = FastAPI(title="Matatu Fare Prediction API")

# Describing what a trip request must contain
class Trip(BaseModel):
    route: str
    distance_km: int
    hour_of_day: int
    day: str
    traffic: str

# A home endpoint, just to confirm the API is alive
@app.get("/")
def home():
    return {"message": "Matatu Fare Prediction API is running"}

# The prediction endpoint
@app.post("/predict")
def predict_fare(trip: Trip):
    # Turning the incoming trip into a one row table
    new_df = pd.DataFrame([trip.dict()])

    # Encoding and aligning to the model columns, same as in the notebook
    encoded = pd.get_dummies(new_df)
    encoded = encoded.reindex(columns=columns, fill_value=0)

    # Predicting the fare
    prediction = model.predict(encoded)
    fare = round(float(prediction[0]))

    return {"predicted_fare_kes": fare}
