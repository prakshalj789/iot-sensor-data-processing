from pathlib import Path
import subprocess
import sys

PROJECT_ROOT = Path(__file__).resolve().parent

scripts = [
    "src/ingestion/generate_sensor_data.py",
    "src/cleaning/clean_sensor_data.py",
    "src/transformation/transform_sensor_data.py",
    "src/export/export_sensor_data.py"
]

for script in scripts:
    print(f"Running: {script}")

    subprocess.run(
        [sys.executable, str(PROJECT_ROOT / script)],
        check=True
    )

print("ETL Pipeline Completed Successfully")