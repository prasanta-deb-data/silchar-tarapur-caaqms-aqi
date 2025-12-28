import pandas as pd
import numpy as np
import os

# =====================================================
# PATHS
# =====================================================
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(
    PROJECT_ROOT, "data", "processed", "cleaned_caaqms_2023_2025.csv"
)

OUTPUT_DIR = os.path.join(PROJECT_ROOT, "outputs", "reports")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# =====================================================
# CONFIG
# =====================================================
POLLUTANTS = ["pm25", "pm10", "no2", "so2", "co", "nh3", "ozone"]

# =====================================================
# LOAD DATA
# =====================================================
def load_data():
    df = pd.read_csv(INPUT_FILE, parse_dates=["datetime"])
    df["year"] = df["datetime"].dt.year
    return df

# =====================================================
# DATA QUALITY SUMMARY
# =====================================================
def data_quality_summary(df):
    total_records = len(df)

    summary = pd.DataFrame({
        "pollutant": POLLUTANTS,
        "availability_percent": [
            round(df[p].notna().mean() * 100, 2) for p in POLLUTANTS
        ],
        "missing_percent": [
            round(df[p].isna().mean() * 100, 2) for p in POLLUTANTS
        ]
    })

    summary["total_records"] = total_records
    return summary


# =====================================================
# YEAR-WISE AVAILABILITY
# =====================================================
def yearly_availability(df):
    yearly = (
        df.groupby("year")[POLLUTANTS]
        .apply(lambda x: x.notna().mean() * 100)
        .round(2)
        .reset_index()
    )
    return yearly


# =====================================================
# AQI ELIGIBILITY
# =====================================================
def aqi_eligibility(df):
    required_pollutants = ["pm25", "pm10", "no2", "so2", "co", "nh3"]

    df["valid_pollutants"] = df[required_pollutants].notna().sum(axis=1)

    eligible_percent = round((df["valid_pollutants"] >= 3).mean() * 100, 2)

    return eligible_percent


# =====================================================
# MAIN RUNNER
# =====================================================
def run_data_quality_metrics():
    print("📊 Running Data Quality Metrics")

    df = load_data()

    # Summary table
    summary = data_quality_summary(df)
    summary.to_csv(
        os.path.join(OUTPUT_DIR, "data_quality_summary.csv"),
        index=False
    )

    # Year-wise availability
    yearly = yearly_availability(df)
    yearly.to_csv(
        os.path.join(OUTPUT_DIR, "pollutant_availability_yearly.csv"),
        index=False
    )

    # AQI eligibility
    eligibility = aqi_eligibility(df)
    with open(
        os.path.join(OUTPUT_DIR, "aqi_eligibility_summary.txt"), "w"
    ) as f:
        f.write(
            f"Percentage of hours eligible for CPCB AQI calculation: {eligibility}%"
        )

    print("✅ Data Quality Metrics Generated")
    print("📁 Outputs saved in outputs/reports/")


if __name__ == "__main__":
    run_data_quality_metrics()
