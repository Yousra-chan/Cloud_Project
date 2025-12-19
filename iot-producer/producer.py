from kafka import KafkaProducer, errors
import time
import json
import random
from datetime import datetime

# Retry jusqu'à ce que Kafka soit prêt
while True:
    try:
        producer = KafkaProducer(
            bootstrap_servers=['kafka:9092'],  # nom du service Docker
            value_serializer=lambda v: json.dumps(v).encode('utf-8')
        )
        print("[INFO] Connecté à Kafka")
        break
    except errors.NoBrokersAvailable:
        print("[WARN] Kafka non prêt, nouvelle tentative dans 5s...")
        time.sleep(5)

# Ensuite ton code de génération de données
devices = ["sensor-1", "sensor-2", "sensor-3"]

while True:
    data = {
        "device_id": random.choice(devices),
        "temperature": round(random.uniform(20, 40), 2),
        "humidity": round(random.uniform(30, 90), 2),
        "timestamp": datetime.utcnow().isoformat()
    }
    producer.send('iot-data', value=data)
    print(f"[SENT] {data}", flush=True)
    time.sleep(2)
