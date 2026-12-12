from pathlib import Path
import pandas as pd
import streamlit as st

path = Path(__file__).parent / "data/processed/sensor_readings.parquet"
df = pd.read_parquet(path)

st.title("IoT Sensor Dashboard")

sensor = st.selectbox("Select Sensor", df["sensor_id"].unique())
df = df[df["sensor_id"] == sensor]

st.metric("Total Readings", len(df))
st.metric("Average Temperature (°C)", round(df["temperature_c"].mean(), 2))
st.metric("Total Alerts", int(df["alert_flag"].sum()))

st.subheader("Sensor Trends")
st.line_chart(df.set_index("timestamp")[["temperature_c", "humidity_pct", "battery_pct"]])

st.subheader("Sensor Data")
st.dataframe(df)