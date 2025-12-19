import json
import time
import psycopg2
from kafka import KafkaConsumer
from kafka.errors import NoBrokersAvailable

DB_PARAMS = {
    'dbname': 'iotdb',
    'user': 'iotuser',
    'password': 'iotpass',
    'host': 'postgres'
}

# 1. Wait for Kafka to be ready
def connect_kafka():
    while True:
        try:
            return KafkaConsumer(
                'iot-data',
                bootstrap_servers='kafka:9092',
                auto_offset_reset='earliest',
                enable_auto_commit=True,
                group_id='spark-consumer-group',
                value_deserializer=lambda m: json.loads(m.decode('utf-8'))
            )
        except NoBrokersAvailable:
            print("Waiting for Kafka brokers...", flush=True)
            time.sleep(5)

consumer = connect_kafka()

# 2. Maintain a persistent DB connection
try:
    conn = psycopg2.connect(**DB_PARAMS)
    cur = conn.cursor()
    print("Connected to PostgreSQL and Kafka. Processing messages...", flush=True)

    for message in consumer:
        data = message.value
        try:
            cur.execute(
                "INSERT INTO iot_metrics (device_id, temperature, humidity, timestamp) VALUES (%s,%s,%s,%s)",
                (data['device_id'], data['temperature'], data['humidity'], data['timestamp'])
            )
            conn.commit()
            print(f"[INSERTED] {data['device_id']} at {data['timestamp']}", flush=True)
        except Exception as e:
            conn.rollback() # Important: rollback if the insert fails
            print(f"[DATABASE ERROR] {e}", flush=True)

except Exception as e:
    print(f"[CRITICAL ERROR] {e}", flush=True)
finally:
    if 'cur' in locals(): cur.close()
    if 'conn' in locals(): conn.close()