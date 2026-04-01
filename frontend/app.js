/**
 * app.js — Alzheimer's AI Predictor
 * API URL is read from window.APP_CONFIG (set in config.js).
 * Change BACKEND_URL in config.js when deploying to production.
 */

const API_URL = (window.APP_CONFIG && window.APP_CONFIG.BACKEND_URL)
  ? window.APP_CONFIG.BACKEND_URL + "/predict"
  : "http://127.0.0.1:8000/predict";

// Form submit is handled inline in index.html (showResult function).
// This file exports helpers for use there.

async function callPredictAPI(payload) {
  const res = await fetch(API_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

window.callPredictAPI = callPredictAPI;