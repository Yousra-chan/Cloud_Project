import pandas as pd
import time
import random
from datetime import datetime
from pathlib import Path

# Output CSV inside container
OUTPUT_FILE = Path("/app/data/iot_data.csv")

# Simulated IoT devices
devices = ["sensor-1", "sensor-2", "sensor-3"]

while True:
    # Generate random sensor data
    data = {
        "device_id": [random.choice(devices)],
        "temperature": [round(random.uniform(20, 40), 2)],
        "humidity": [round(random.uniform(30, 90), 2)],
        "timestamp": [datetime.utcnow().isoformat()]
    }
    
    df = pd.DataFrame(data)

    # Append to CSV or create new
    if OUTPUT_FILE.exists():
        df.to_csv(OUTPUT_FILE, mode='a', header=False, index=False)
    else:
        df.to_csv(OUTPUT_FILE, index=False)

    # Print row for Docker logs (flush ensures real-time output)
    print(df.to_dict(orient="records")[0], flush=True)

    # Wait 2 seconds before generating next row
    time.sleep(2)
