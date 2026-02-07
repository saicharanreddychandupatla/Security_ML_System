from fastapi import FastAPI
from pydantic import BaseModel
import time

from prometheus_client import Counter, Histogram, generate_latest
from fastapi.responses import Response

from ml.model_service import AnomalyDetectionService

app = FastAPI(title="Security Anomaly Detection API")

import os

MODEL_PATH = os.getenv("MODEL_PATH", "ml/models/anomaly_v1.onnx")
service = AnomalyDetectionService(MODEL_PATH)


# 🔹 Metrics
REQUEST_COUNT = Counter(
    "predict_requests_total",
    "Total prediction requests"
)

ANOMALY_COUNT = Counter(
    "anomalies_detected_total",
    "Total anomalies detected"
)

REQUEST_LATENCY = Histogram(
    "predict_latency_seconds",
    "Prediction latency"
)


class Event(BaseModel):
    event: dict


@app.post("/predict")
def predict(event: Event):
    start = time.time()

    REQUEST_COUNT.inc()
    result = service.predict(event.event)

    if result["is_anomaly"]:
        ANOMALY_COUNT.inc()

    REQUEST_LATENCY.observe(time.time() - start)
    return result


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")


@app.get("/health")
def health():
    return {"status": "ok"}