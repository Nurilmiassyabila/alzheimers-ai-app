import joblib

# Load model
pipeline = joblib.load("models/alzheimer_pipeline.pkl")

def predict(data):
    prediction = pipeline.predict([data])
    probability = pipeline.predict_proba([data])

    return int(prediction[0]), float(max(probability[0]))
