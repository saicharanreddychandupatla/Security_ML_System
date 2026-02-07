import os
import time
import json
from kafka import KafkaConsumer
from kafka.errors import NoBrokersAvailable

from ml.model_service import AnomalyDetectionService


# --- Config from environment (production rule) ---
KAFKA_TOPIC = os.environ.get("KAFKA_TOPIC", "security-events")
KAFKA_BOOTSTRAP_SERVERS = os.environ.get("KAFKA_BOOTSTRAP_SERVERS", "kafka:9092")
MODEL_PATH = os.environ.get("MODEL_PATH", "/app/ml/models/anomaly_v1.onnx")


# --- Load model once (safe) ---
service = AnomalyDetectionService(MODEL_PATH)
print("✅ Model loaded")


# --- Kafka connection with retry (CRITICAL FIX) ---
consumer = None

while consumer is None:
    try:
        print("⏳ Attempting to connect to Kafka...")
        consumer = KafkaConsumer(
            KAFKA_TOPIC,
            bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
            value_deserializer=lambda v: json.loads(v.decode("utf-8")),
            group_id="ml-anomaly-detector",
            auto_offset_reset="latest",
            enable_auto_commit=True,
        )
        print("✅ Connected to Kafka")
    except NoBrokersAvailable:
        print("⚠️ Kafka not ready, retrying in 5 seconds...")
        time.sleep(5)


# --- Idempotency cache (demo) ---
processed_offsets = set()

print("🚀 Kafka consumer started, waiting for messages...")


for message in consumer:
    message_id = (message.partition, message.offset)

    if message_id in processed_offsets:
        continue

    processed_offsets.add(message_id)

    result = service.predict(message.value)
    print(result)
