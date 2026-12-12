# ============================================================
# PROJECT: IoT Sensor Data Processing
# MODULE: Data Cleaning
# FILE: clean_sensor_data.py
# PURPOSE: Clean and validate raw IoT sensor data
# ============================================================

from pathlib import Path
import pandas as pd

# ------------------------------------------------------------
# 1. PROJECT CONFIGURATION
# ------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = PROJECT_ROOT / "data" / "raw" / "iot_sensor_readings.csv"

PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"

OUTPUT_FILE = PROCESSED_DATA_DIR / "cleaned_sensor_readings.csv"

# ------------------------------------------------------------
# 2. LOAD RAW DATA
# ------------------------------------------------------------

df = pd.read_csv(INPUT_FILE)

print("Raw dataset loaded successfully")

print("Total records before cleaning:", len(df))

print("Dataset shape:", df.shape)

# ------------------------------------------------------------
# 3. REMOVE DUPLICATE RECORDS
# ------------------------------------------------------------

before_count = len(df)

df = df.drop_duplicates(ignore_index=True)

after_count = len(df)

print("\n========== DUPLICATE REMOVAL ==========")

print("Records before removal:", before_count)

print("Duplicate records removed:", before_count - after_count)

print("Records after removal:", after_count)

print("Remaining duplicate rows:", df.duplicated().sum())

print("Remaining duplicate reading IDs:",
      df["reading_id"].duplicated().sum())


# ------------------------------------------------------------
# 4. HANDLE INVALID SENSOR READINGS
# ------------------------------------------------------------

print("\n========== INVALID READING TREATMENT ==========")

# Handle invalid temperature
df.loc[
    df["temperature_c"] > 100,
    "temperature_c"
] = float("nan")

# Handle invalid humidity
df.loc[
    (df["humidity_pct"] < 0) |
    (df["humidity_pct"] > 100),
    "humidity_pct"
] = float("nan")

# Handle invalid battery percentage
df.loc[
    (df["battery_pct"] < 0) |
    (df["battery_pct"] > 100),
    "battery_pct"
] = float("nan")

print("Invalid readings converted into missing values")

print("\nMissing values after invalid reading treatment:")

print(df.isnull().sum())

print("Total records:", len(df))


# ------------------------------------------------------------
# 5. TIMESTAMP DATA TYPE CONVERSION
# ------------------------------------------------------------

print("\n========== TIMESTAMP CONVERSION ==========")

print("Data type before conversion:", df["timestamp"].dtype)

df["timestamp"] = pd.to_datetime(
    df["timestamp"],
    errors="coerce",
    dayfirst=False
)

print("Data type after conversion:", df["timestamp"].dtype)

print("Invalid or missing timestamps:",
      df["timestamp"].isnull().sum())

print("\nFirst five timestamps:")

print(df["timestamp"].head())


# ------------------------------------------------------------
# 6. SORT SENSOR READINGS
# ------------------------------------------------------------

print("\n========== SORT SENSOR READINGS ==========")

df = df.sort_values(
    by=["sensor_id", "timestamp"],
    ascending=True,
    ignore_index=True
)

print("Sensor readings sorted successfully")

print("Total records after sorting:", len(df))

print("\nFirst five sorted records:")

print(df.head().to_string(index=False))

print("\nLast five sorted records:")

print(df.tail().to_string(index=False))


# ------------------------------------------------------------
# 7. HANDLE MISSING VALUES
# ------------------------------------------------------------

print("\n========== MISSING VALUE TREATMENT ==========")

print("Missing values before treatment:")

print(df.isnull().sum())

# Define numerical sensor columns

sensor_columns = [
    "temperature_c",
    "humidity_pct",
    "battery_pct"
]

# Apply sensor-wise linear interpolation

df[sensor_columns] = (
    df.groupby("sensor_id")[sensor_columns]
    .transform(
        lambda x: x.interpolate(
            method="linear",
            limit_direction="both"
        )
    )
)

# Round numerical readings to two decimal places

df[sensor_columns] = df[sensor_columns].round(2)

print("\nMissing values after treatment:")

print(df.isnull().sum())

print("\nTotal remaining missing values:",
      df.isnull().sum().sum())

print("Total records:", len(df))


# ------------------------------------------------------------
# 8. DATA QUALITY VALIDATION
# ------------------------------------------------------------

print("\n========== DATA QUALITY VALIDATION ==========")

# Check missing values
missing_values = df.isnull().sum().sum()

# Check duplicate records
duplicate_rows = df.duplicated().sum()

# Check duplicate reading IDs
duplicate_ids = df["reading_id"].duplicated().sum()

# Check invalid temperature
invalid_temperature = (
    df["temperature_c"] > 100
).sum()

# Check invalid humidity
invalid_humidity = (
    (df["humidity_pct"] < 0) |
    (df["humidity_pct"] > 100)
).sum()

# Check invalid battery
invalid_battery = (
    (df["battery_pct"] < 0) |
    (df["battery_pct"] > 100)
).sum()

# Check invalid timestamps
invalid_timestamps = df["timestamp"].isnull().sum()

# Count unique sensors
unique_sensors = df["sensor_id"].nunique()

# Display validation results

print("Missing values:", missing_values)

print("Duplicate rows:", duplicate_rows)

print("Duplicate reading IDs:", duplicate_ids)

print("Invalid temperature readings:", invalid_temperature)

print("Invalid humidity readings:", invalid_humidity)

print("Invalid battery readings:", invalid_battery)

print("Invalid timestamps:", invalid_timestamps)

print("Unique sensors:", unique_sensors)

print("Total records:", len(df))

# Final validation condition

if (
    missing_values == 0
    and duplicate_rows == 0
    and duplicate_ids == 0
    and invalid_temperature == 0
    and invalid_humidity == 0
    and invalid_battery == 0
    and invalid_timestamps == 0
    and unique_sensors == 100
    and len(df) == 10000
):
    print("\nData Quality Validation PASSED")

else:
    raise ValueError("Data Quality Validation FAILED")



# ------------------------------------------------------------
# 9. SAVE CLEANED DATASET
# ------------------------------------------------------------

print("\n========== SAVE CLEANED DATASET ==========")

# Create processed data directory

PROCESSED_DATA_DIR.mkdir(
    parents=True,
    exist_ok=True
)

# Save cleaned dataset

df.to_csv(OUTPUT_FILE, index=False)

# Display final information

print("Cleaned dataset saved successfully")

print("Output file:", OUTPUT_FILE)

print("Total records:", len(df))

print("Dataset shape:", df.shape)

print("\n========== DATA CLEANING COMPLETED ==========")