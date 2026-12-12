# ============================================================
# PROJECT: IoT Sensor Data Processing
# MODULE: Data Ingestion
# FILE: inspect_sensor_data.py
# PURPOSE: Inspect raw IoT sensor dataset
# ============================================================

from pathlib import Path 
import pandas as pd 

#------------------------------------------------------------
# PROJECT CONFIGURATION
#------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = PROJECT_ROOT/"data"/"raw"/"iot_sensor_readings.csv"

#------------------------------------------------------------
# LOAD RAW DATA
#------------------------------------------------------------
df = pd.read_csv(INPUT_FILE)

#------------------------------------------------------------
# basic dataset information 
#------------------------------------------------------------
print("Total rows and columns:", df.shape)
print("\nColumn names:")
print(df.columns.tolist())

#------------------------------------------------------------
#VIEW DATA RECORDS
#------------------------------------------------------------
print(df.head().to_string(index=False))
print("\n========== LAST FIVE RECORDS ==========")
print(df.tail().to_string(index=False))

#------------------------------------------------------------
# DATA TYPES AND DATASET STRUCTURE
#------------------------------------------------------------

print("\n========== DATASET INFORMATION ==========")
df.info()

#------------------------------------------------------------
# STATISTICAL SUMMARY
#------------------------------------------------------------

print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe().to_string())

#------------------------------------------------------------
# MISSING VALUE CHECK
#------------------------------------------------------------

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())


#------------------------------------------------------------
# DUPLICATE RECORD CHECK
#------------------------------------------------------------

print("\n========== DUPLICATE RECORDS ==========")

print("Duplicate full rows:", df.duplicated().sum())

print("Duplicate reading IDs:", df["reading_id"].duplicated().sum())


#------------------------------------------------------------
# INVALID SENSOR READING CHECK
#------------------------------------------------------------

print("\n========== INVALID SENSOR READINGS ==========")

print("Invalid temperature readings:",
      (df["temperature_c"] > 100).sum())

print("Invalid humidity readings:",
      ((df["humidity_pct"] < 0) |
       (df["humidity_pct"] > 100)).sum())

print("Invalid battery readings:",
      ((df["battery_pct"] < 0) |
       (df["battery_pct"] > 100)).sum())