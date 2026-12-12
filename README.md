# IoT Sensor Data Processing

## Project Overview

A Python-based ETL pipeline for processing IoT sensor data. The project generates synthetic sensor readings, performs data cleaning and transformation, and stores processed data in Parquet format for analysis and visualization.

## Technologies Used

- Python
- Pandas
- PyArrow
- Apache Parquet
- Streamlit

## Project Features

- Generation of 10,000 unique readings from 100 simulated IoT sensors.
- Missing value treatment using linear interpolation.
- Duplicate removal and data validation.
- Feature engineering and sensor-wise aggregation.
- Parquet storage with Snappy compression.
- Automated ETL pipeline.
- Interactive sensor monitoring dashboard.

## Project Workflow

Data Generation → Data Cleaning → Data Transformation → Parquet Storage → Dashboard

## How to Run

### Install Dependencies

`pip install -r requirements.txt`

### Run ETL Pipeline

`python run_pipeline.py`

### Launch Dashboard

`python -m streamlit run dashboard.py`

## Dashboard

The dashboard allows users to select individual sensors, view temperature, humidity and battery trends, and identify abnormal readings.

## Project Scope

This project uses synthetic IoT sensor data for batch processing and analysis rather than live sensor streaming.

## Author

Prakshal Jain