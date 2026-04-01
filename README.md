# 🧠 Alzheimer's AI Predictor

An AI-powered clinical decision support tool for predicting Alzheimer's disease risk using a Random Forest machine learning model trained on 35+ patient biomarkers.

![Model Accuracy](https://img.shields.io/badge/Accuracy-94.2%25-brightgreen)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## ✨ Features

- ⚡ **Instant Predictions** — sub-second inference via FastAPI
- 🧪 **Random Forest Model** — trained on 35+ clinical biomarkers
- 🎨 **Modern UI** — responsive Tailwind CSS dashboard
- 📊 **Prediction History** — stored locally in browser (localStorage)
- 🔒 **Privacy First** — no patient data stored on server

---

## 📁 Project Structure

```
alzheimers-ai-app/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── config.py       # Env var configuration
│   │   ├── main.py         # FastAPI app & endpoints
│   │   ├── model.py        # Model loader & predict function
│   │   ├── schema.py
│   │   └── utils.py
│   ├── data/
│   │   └── alzheimers_disease_data.csv
│   ├── models/
│   │   └── alzheimer_pipeline.pkl   # Trained model (4MB)
│   ├── .env.example        # Environment variable template
│   ├── Dockerfile
│   ├── requirements.txt
│   └── train.py            # Re-train the model from scratch
│
├── frontend/
│   ├── config.js           # ⚠️ Change BACKEND_URL here for production
│   ├── app.js
│   ├── index.html
│   └── style.css
│
├── render.yaml             # Render.com deploy config
├── .gitignore
└── README.md
```

---

## 🚀 Quick Start (Local)

### 1. Backend

```bash
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Copy env file
cp .env.example .env

# Run server
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

API is now live at: `http://127.0.0.1:8000`
Interactive docs: `http://127.0.0.1:8000/docs`

### 2. Frontend

Open `frontend/index.html` directly in your browser — no build step needed.

> Make sure `frontend/config.js` has `BACKEND_URL: "http://127.0.0.1:8000"` for local dev.

---

## 🌐 Deploy to Production

### Backend → [Render.com](https://render.com) (Free Tier)

1. Push this repo to GitHub
2. Go to [render.com](https://render.com) → New → Web Service
3. Connect your GitHub repo
4. Render will auto-detect the `render.yaml` file
5. Set the environment variable:
   ```
   CORS_ORIGINS = https://your-frontend-domain.vercel.app
   ```
6. Deploy — your backend URL will be: `https://alzheimers-ai-backend.onrender.com`

### Frontend → [Vercel](https://vercel.com) (Free Tier)

1. Go to [vercel.com](https://vercel.com) → New Project
2. Import your GitHub repo
3. Set **Root Directory** to `frontend`
4. Deploy

### After Deploy — Update Frontend Config

Edit `frontend/config.js`:
```js
window.APP_CONFIG = {
  BACKEND_URL: "https://alzheimers-ai-backend.onrender.com", // ← your Render URL
};
```
Then push the change — Vercel will auto-redeploy.

---

## 🔁 Retrain the Model

```bash
cd backend
source venv/bin/activate
python train.py
```

This will overwrite `models/alzheimer_pipeline.pkl` with the newly trained model.

---

## 📡 API Reference

### `GET /`
Health check.
```json
{ "status": "ok", "model": "alzheimer_pipeline.pkl" }
```

### `POST /predict`
Predict Alzheimer's risk for a patient.

**Request body** — all 33 clinical features as a JSON object. Key required fields:
| Field | Type | Example |
|-------|------|---------|
| `Age` | int | `75` |
| `BMI` | float | `28.5` |
| `MMSE` | int | `15` |
| ... | ... | ... |

**Response:**
```json
{
  "prediction": 0,
  "risk": "Low Risk",
  "confidence": "63.88%"
}
```

---

## ⚠️ Disclaimer

This tool is for **clinical decision support only**. It is not a substitute for professional medical diagnosis. Always consult a qualified neurologist.

---

## 📄 License

MIT License — free to use, modify, and distribute.
