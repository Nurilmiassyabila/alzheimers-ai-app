from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.model import predict
from app.config import CORS_ORIGINS

app = FastAPI(
    title="Alzheimer's AI Predictor API",
    description="Random Forest model for Alzheimer's disease risk prediction.",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health_check():
    return {"status": "ok", "model": "alzheimer_pipeline.pkl"}

@app.post("/predict")
def predict_alzheimer(data: dict):
    input_data = list(data.values())
    pred, prob = predict(input_data)

    return {
        "prediction": pred,
        "risk": "High Risk" if pred == 1 else "Low Risk",
        "confidence": f"{prob * 100:.2f}%"
    }
