# ============================================================
# PROJECT: IoT Sensor Data Processing
# MODULE: Data Transformation
# FILE: transform_sensor_data.py
# PURPOSE: Feature engineering and sensor-level aggregation
# ============================================================

from pathlib import Path
import pandas as pd

# ------------------------------------------------------------
# 1. PROJECT CONFIGURATION
# ------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"

INPUT_FILE = PROCESSED_DATA_DIR / "cleaned_sensor_readings.csv"

OUTPUT_FILE = PROCESSED_DATA_DIR / "transformed_sensor_readings.csv"

SUMMARY_FILE = PROCESSED_DATA_DIR / "sensor_summary.csv"

# ------------------------------------------------------------
# 2. LOAD CLEANED DATA
# ------------------------------------------------------------

df = pd.read_csv(INPUT_FILE, parse_dates=["timestamp"])

print("\n========== CLEANED DATA LOADED ==========")

print("Dataset shape:", df.shape)

# ------------------------------------------------------------
# 3. FEATURE ENGINEERING
# ------------------------------------------------------------

df["reading_date"] = df["timestamp"].dt.date

df["reading_hour"] = df["timestamp"].dt.hour

df["temperature_f"] = (
    df["temperature_c"] * 9 / 5 + 32
).round(2)

df["battery_status"] = "Normal"

df.loc[
    df["battery_pct"] < 20,
    "battery_status"
] = "Low"

df["alert_flag"] = (
    (df["temperature_c"] > 35) |
    (df["humidity_pct"] > 75) |
    (df["battery_pct"] < 20)
).astype(int)

print("\n========== FEATURE ENGINEERING ==========")

print("New dataset shape:", df.shape)

print(df.head().to_string(index=False))

print("Total alerts:", df["alert_flag"].sum())

# ------------------------------------------------------------
# 4. SENSOR-LEVEL AGGREGATION
# ------------------------------------------------------------

sensor_summary = df.groupby("sensor_id").agg(

    avg_temperature=("temperature_c", "mean"),

    min_temperature=("temperature_c", "min"),

    max_temperature=("temperature_c", "max"),

    avg_humidity=("humidity_pct", "mean"),

    min_battery=("battery_pct", "min"),

    total_readings=("reading_id", "count"),

    total_alerts=("alert_flag", "sum")

).reset_index()

sensor_summary = sensor_summary.round(2)

print("\n========== SENSOR SUMMARY ==========")

print(sensor_summary.head().to_string(index=False))

print("Total sensors:", len(sensor_summary))

# ------------------------------------------------------------
# 5. VALIDATE TRANSFORMED DATA
# ------------------------------------------------------------

if (
    len(df) != 10000
    or df.isnull().sum().sum() != 0
    or len(sensor_summary) != 100
    or sensor_summary["total_readings"].sum() != len(df)
):
    raise ValueError("Transformation validation failed")

print("\nTransformation validation PASSED")

# ------------------------------------------------------------
# 6. SAVE TRANSFORMED DATASETS
# ------------------------------------------------------------

df.to_csv(OUTPUT_FILE, index=False)

sensor_summary.to_csv(SUMMARY_FILE, index=False)

print("\n========== TRANSFORMATION COMPLETED ==========")

print("Transformed dataset:", OUTPUT_FILE)

print("Sensor summary:", SUMMARY_FILE)

print("Transformed dataset shape:", df.shape)

print("Sensor summary shape:", sensor_summary.shape)