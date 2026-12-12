# ============================================================
# PROJECT: IoT Sensor Data Processing
# MODULE: Data Ingestion
# FILE: generate_sensor_data.py
# PURPOSE: Generate synthetic IoT sensor readings
# ============================================================


import random
from datetime import datetime,timedelta
from pathlib import Path

import pandas as pd

# ------------------------------------------------------------
# 1. PROJECT CONFIGURATION
# ------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

OUTPUT_FILE = RAW_DATA_DIR / "iot_sensor_readings.csv"

NUM_SENSORS = 100

READINGS_PER_SENSOR = 100

START_TIME=datetime(2026,11,1,0,0,0)

# ------------------------------------------------------------
# 2. GENERATE SENSOR DATA
# ------------------------------------------------------------

def generate_sensor_data():
    random.seed(42)
    records =[]

    for sensor_number in range (1,NUM_SENSORS + 1):
        sensor_id = f"sensor_{sensor_number:03d}"

        base_temperature = random.uniform(18,40)

        base_humidity= random.uniform(30,80)
        initial_battery= random.uniform(80,100)

        for reading_number in range (READINGS_PER_SENSOR):
            timestamp = START_TIME + timedelta(
                minutes=reading_number*5)
            
            temperature = round(
                random.gauss(base_temperature,2.0),2
                )

            humidity=round (
                max(0,min(100,random.gauss(base_humidity,4.0))),2
            )

            battery = round (
                max(0,initial_battery - reading_number * 0.03),2
            )

            record = {
                "reading_id": f"Read_{len(records) + 1:06d}",
                "sensor_id": sensor_id, 
                "timestamp":timestamp,
                "temperature_c":temperature,
                "humidity_pct":humidity,
                "battery_pct":battery
            }

            records.append(record)

    df=pd.DataFrame(records)


# --------------------------------------------------------
# 3. INTRODUCE DATA QUALITY ISSUES
# --------------------------------------------------------


    # Missing values
    df.loc[10,"temperature_c"] = None
    df.loc[250,"humidity_pct"] = None
    df.loc[500,"battery_pct"] = None

    #Invalid reading
    df.loc[100,"temperature_c"] = 150.0
    df.loc[200,"humidity_pct"] = 120.0
    df.loc[300,"battery_pct"] = -5.0

    #Duplicate records
    duplicate_rows=df.iloc[[5,25,45]].copy()

    df = pd.concat([df,duplicate_rows],
               ignore_index=True
    )
    return df


# ------------------------------------------------------------
# 4. SAVE RAW DATASET
# ------------------------------------------------------------

def main():
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

    sensor_df = generate_sensor_data()

    sensor_df.to_csv(OUTPUT_FILE,index=False)

    print("Iot Sensor Data Generation Completed")

    print(f"Output File: {OUTPUT_FILE}")

    print(f"Total Records: {len(sensor_df)}")
          
    print(f"Unique readings: {sensor_df['reading_id'].nunique()}")

    print("\nFirst five records:")

    print(sensor_df.head())


# ------------------------------------------------------------
# 5. PROGRAM ENTRY POINT
# ------------------------------------------------------------

if __name__ == "__main__":
    main()

