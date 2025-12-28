import pandas as pd
import os
from aggregation_utils import aggregate_aqi

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT = os.path.join(PROJECT_ROOT, "data", "processed", "cpcb_aqi_2023_2025.csv")
OUTPUT = os.path.join(PROJECT_ROOT, "data", "processed", "aqi_yearly.csv")

def run_yearly_aqi():
    df = pd.read_csv(INPUT, parse_dates=["datetime"])
    yearly = aggregate_aqi(df, "Y", "year")
    yearly.to_csv(OUTPUT, index=False)
    print("✅ Yearly AQI saved")

if __name__ == "__main__":
    run_yearly_aqi()
