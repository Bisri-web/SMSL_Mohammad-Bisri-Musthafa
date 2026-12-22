"""Local Flask inference API with five Prometheus metrics."""
import os
import time
from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, request
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Gauge, Histogram, generate_latest

app = Flask(__name__)
REQUESTS = Counter("ml_inference_requests_total", "HTTP requests handled by inference service", ["method", "status"])
LATENCY = Histogram("ml_inference_duration_seconds", "Request latency in seconds", buckets=(0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1, 2.5, 5))
PREDICTIONS = Counter("ml_predictions_total", "Prediction count by churn outcome", ["outcome"])
IN_PROGRESS = Gauge("ml_inference_in_progress", "Inference HTTP requests currently being handled")
MODEL_LOADED = Gauge("ml_model_loaded", "Whether a model is loaded (1=yes, 0=no)")

MODEL_PATH = Path(os.getenv("MODEL_PATH", "../Membangun_model/artifacts/model.joblib"))
RAW_DATA_PATH = Path(os.getenv("RAW_DATA_PATH", "../Membangun_model/WA_Fn-UseC_-Telco-Customer-Churn.csv"))
model = None
try:
    model = joblib.load(MODEL_PATH)
    MODEL_LOADED.set(1)
except (FileNotFoundError, OSError, ValueError):
    MODEL_LOADED.set(0)


def transform_records(records):
    """Convert raw customer dictionaries to the one-hot feature schema of the model."""
    frame = pd.DataFrame(records)
    frame = frame.drop(columns=["Churn", "customerID"], errors="ignore")
    if "TotalCharges" in frame:
        frame["TotalCharges"] = pd.to_numeric(frame["TotalCharges"].astype(str).str.strip(), errors="coerce")
        median = 0.0
        if RAW_DATA_PATH.exists():
            raw = pd.read_csv(RAW_DATA_PATH, usecols=["TotalCharges"])
            median = pd.to_numeric(raw["TotalCharges"].astype(str).str.strip(), errors="coerce").median()
        frame["TotalCharges"] = frame["TotalCharges"].fillna(median)
    categorical = frame.select_dtypes(include=["object", "category"]).columns
    frame = pd.get_dummies(frame, columns=list(categorical), dtype=int)
    expected = list(getattr(model, "feature_names_in_", frame.columns))
    return frame.reindex(columns=expected, fill_value=0)


@app.before_request
def begin_request():
    if request.path != "/metrics":
        request._ml_started = time.perf_counter()
        IN_PROGRESS.inc()


@app.after_request
def finish_request(response):
    if request.path != "/metrics":
        elapsed = time.perf_counter() - getattr(request, "_ml_started", time.perf_counter())
        LATENCY.observe(elapsed)
        REQUESTS.labels(request.method, str(response.status_code)).inc()
        IN_PROGRESS.dec()
    return response


@app.get("/health")
def health():
    return jsonify({"status": "ok", "model_loaded": model is not None})


@app.get("/metrics")
def metrics():
    return app.response_class(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


@app.post("/predict")
def predict():
    if model is None:
        return jsonify({"error": f"Model not found at {MODEL_PATH}; train modelling_tuning.py first"}), 503
    payload = request.get_json(silent=True) or {}
    records = payload.get("instances", [payload])
    if not isinstance(records, list) or not records:
        return jsonify({"error": "Provide a non-empty 'instances' list of raw customer records"}), 400
    features = transform_records(records)
    labels = model.predict(features).astype(int).tolist()
    probabilities = model.predict_proba(features)[:, 1].tolist()
    results = []
    for label, probability in zip(labels, probabilities):
        outcome = "churn" if label == 1 else "no_churn"
        PREDICTIONS.labels(outcome).inc()
        results.append({"prediction": outcome, "churn_probability": round(float(probability), 6)})
    return jsonify({"predictions": results})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8000")), threaded=True)
