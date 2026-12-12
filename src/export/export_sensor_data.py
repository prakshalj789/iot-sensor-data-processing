# ============================================================
# PROJECT: IoT Sensor Data Processing
# MODULE: Data Loading
# FILE: export_sensor_data.py
# PURPOSE: Export processed datasets into Parquet format
# ============================================================

from pathlib import Path
import pandas as pd

# ------------------------------------------------------------
# 1. PROJECT CONFIGURATION
# ------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"

READINGS_CSV = PROCESSED_DATA_DIR / "transformed_sensor_readings.csv"

SUMMARY_CSV = PROCESSED_DATA_DIR / "sensor_summary.csv"

READINGS_PARQUET = PROCESSED_DATA_DIR / "sensor_readings.parquet"

SUMMARY_PARQUET = PROCESSED_DATA_DIR / "sensor_summary.parquet"

# ------------------------------------------------------------
# 2. LOAD TRANSFORMED DATASETS
# ------------------------------------------------------------

readings_df = pd.read_csv(
    READINGS_CSV,
    parse_dates=["timestamp", "reading_date"]
)

summary_df = pd.read_csv(SUMMARY_CSV)

print("\n========== DATASETS LOADED ==========")

print("Sensor readings shape:", readings_df.shape)

print("Sensor summary shape:", summary_df.shape)

# ------------------------------------------------------------
# 3. EXPORT TO PARQUET
# ------------------------------------------------------------

readings_df.to_parquet(
    READINGS_PARQUET,
    engine="pyarrow",
    compression="snappy",
    index=False
)

summary_df.to_parquet(
    SUMMARY_PARQUET,
    engine="pyarrow",
    compression="snappy",
    index=False
)

print("\n========== PARQUET EXPORT ==========")

print("Sensor readings exported successfully")

print("Sensor summary exported successfully")

# ------------------------------------------------------------
# 4. VERIFY PARQUET FILES
# ------------------------------------------------------------

verified_readings = pd.read_parquet(READINGS_PARQUET)

verified_summary = pd.read_parquet(SUMMARY_PARQUET)

pd.testing.assert_frame_equal(
    readings_df,
    verified_readings
)

pd.testing.assert_frame_equal(
    summary_df,
    verified_summary
)

print("\nParquet validation PASSED")

# ------------------------------------------------------------
# 5. FILE SIZE COMPARISON
# ------------------------------------------------------------

csv_size = READINGS_CSV.stat().st_size

parquet_size = READINGS_PARQUET.stat().st_size

reduction = (
    (csv_size - parquet_size) / csv_size
) * 100

print("\n========== FILE SIZE COMPARISON ==========")

print(f"CSV size: {csv_size / 1024:.2f} KB")

print(f"Parquet size: {parquet_size / 1024:.2f} KB")

print(f"Storage reduction: {reduction:.2f}%")

# ------------------------------------------------------------
# 6. FINAL OUTPUT
# ------------------------------------------------------------

print("\n========== DATA LOADING COMPLETED ==========")

print("Readings file:", READINGS_PARQUET)

print("Summary file:", SUMMARY_PARQUET)

print("Total readings:", len(verified_readings))

print("Total sensors:", len(verified_summary))