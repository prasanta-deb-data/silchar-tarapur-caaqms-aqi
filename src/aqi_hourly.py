import pandas as pd
import os
from aggregation_utils import aggregate_aqi

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT = os.path.join(PROJECT_ROOT, "data", "processed", "cpcb_aqi_2023_2025.csv")
OUTPUT = os.path.join(PROJECT_ROOT, "data", "processed", "aqi_hourly.csv")

def run_hourly_aqi():
    df = pd.read_csv(INPUT, parse_dates=["datetime"])
    hourly = aggregate_aqi(df, "H", "datetime")
    hourly.to_csv(OUTPUT, index=False)
    print("✅ Hourly AQI saved")

if __name__ == "__main__":
    run_hourly_aqi()
