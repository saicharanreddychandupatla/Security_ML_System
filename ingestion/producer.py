from ingestion import KafkaProducer
import json
import time
import csv

producer = KafkaProducer(
    bootstrap_servers="kafka:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)
topic = "security-events"
with open("data/UNSW_NB15_training-set.csv") as f:
    reader = csv.DictReader(f)

    for row in reader:
        producer.send(topic, row)
        print("Sent event")

        time.sleep(0.01)