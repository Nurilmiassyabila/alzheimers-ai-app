import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# Load dataset
df = pd.read_csv("data/alzheimers_disease_data.csv")

# Drop kolom tidak penting
df = df.drop(["PatientID", "DoctorInCharge"], axis=1)

# Pisahkan fitur & target
X = df.drop("Diagnosis", axis=1)
y = df["Diagnosis"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Pipeline (scaler + model)
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("model", RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        random_state=42
    ))
])

# Train model
pipeline.fit(X_train, y_train)

# Evaluasi
y_pred = pipeline.predict(X_test)
acc = accuracy_score(y_test, y_pred)

print(f"Accuracy: {acc * 100:.2f}%")

# Simpan model
joblib.dump(pipeline, "models/alzheimer_pipeline.pkl")

print("Model berhasil disimpan!")
