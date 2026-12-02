import joblib
import pandas as pd
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from pathlib import Path

pipeline_path = Path(__file__).parent / "car_price_pipeline.pkl"
pipeline = joblib.load(pipeline_path)
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class CarDetails(BaseModel):
    year: int
    mileage: float
    tax: float
    mpg: float
    engineSize: float
    model: str
    transmission: str
    fuelType: str

@app.get("/")
def home():
    return {"message": " Car Price Prediction is running!"}

@app.post("/predict")
def predict_price(car: CarDetails):
    input_data = pd.DataFrame([car.model_dump()])
    prediction = pipeline.predict(input_data)

    return{
        "predicted_price": round(float(prediction[0]), 2)

    }