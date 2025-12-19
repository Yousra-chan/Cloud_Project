CREATE TABLE IF NOT EXISTS iot_metrics (
    id SERIAL PRIMARY KEY,
    device_id TEXT,
    temperature DOUBLE PRECISION,
    humidity DOUBLE PRECISION,
    timestamp TEXT
);
