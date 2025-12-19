import pandas as pd
import time
import psycopg2
from pathlib import Path

INPUT_FILE = Path("/app/data/iot_data.csv")

DB_PARAMS = {
    'dbname': 'iotdb',
    'user': 'iotuser',
    'password': 'iotpass',
    'host': 'postgres'
}

while True:
    if INPUT_FILE.exists():
        print(f"[INFO] Found {INPUT_FILE}, reading data...", flush=True)
        df = pd.read_csv(INPUT_FILE)
        print(f"[INFO] Rows to insert: {len(df)}", flush=True)
        try:
            conn = psycopg2.connect(**DB_PARAMS)
            cur = conn.cursor()
            for _, row in df.iterrows():
                cur.execute(
                    "INSERT INTO iot_metrics (device_id, temperature, humidity, timestamp) VALUES (%s,%s,%s,%s)",
                    (row.device_id, row.temperature, row.humidity, row.timestamp)
                )
                print(f"[INSERTED] {row.device_id}, temp={row.temperature}, humidity={row.humidity}, ts={row.timestamp}", flush=True)
            conn.commit()
            print("[INFO] Commit successful", flush=True)
            cur.close()
            conn.close()
            INPUT_FILE.unlink()  # delete file after processing
            print(f"[INFO] {INPUT_FILE} deleted after processing", flush=True)
        except Exception as e:
            print(f"[ERROR] {e}", flush=True)
    else:
        print("[INFO] No new data found, waiting...", flush=True)
    time.sleep(2)
