from fastapi import FastAPI
import joblib
import os

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "house_model.pkl")
loaded_model = joblib.load(MODEL_PATH)

@app.get("/predict")
def predict(size: int):
    prediction = loaded_model.predict([[size]])
    return {"predicted_price": prediction[0]}