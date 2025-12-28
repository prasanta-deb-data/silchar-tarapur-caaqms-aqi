"""
MASTER PIPELINE – Silchar–Tarapur CAAQMS AQI Project

Flow:
Raw Data
 → ingestion.py
 → cleaning.py
 → aqi_calculation.py
 → aqi_hourly.py
 → aqi_daily.py
 → aqi_monthly.py
 → aqi_quarterly.py
 → aqi_yearly.py
"""

from ingestion import run_ingestion
from cleaning import run_cleaning
from aqi_calculation import run_aqi_calculation

from aqi_hourly import run_hourly_aqi
from aqi_daily import run_daily_aqi
from aqi_monthly import run_monthly_aqi
from aqi_quarterly import run_quarterly_aqi
from aqi_yearly import run_yearly_aqi


def main():
    print("\n🚀 STARTING FULL CAAQMS AQI PIPELINE\n")

    # --------------------------------------------------
    # STEP 1: INGESTION
    # --------------------------------------------------
    print("🔹 STEP 1: INGESTION")
    df_ingested = run_ingestion()
    print(f"✔ Ingested shape: {df_ingested.shape}\n")

    # --------------------------------------------------
    # STEP 2: CLEANING
    # --------------------------------------------------
    print("🔹 STEP 2: CLEANING")
    df_cleaned = run_cleaning()
    print(f"✔ Cleaned shape: {df_cleaned.shape}\n")

    # --------------------------------------------------
    # STEP 3: CPCB AQI CALCULATION (HOURLY)
    # --------------------------------------------------
    print("🔹 STEP 3: CPCB AQI CALCULATION")
    df_aqi = run_aqi_calculation()
    print(f"✔ AQI calculated shape: {df_aqi.shape}\n")

    # --------------------------------------------------
    # STEP 4: TEMPORAL AQI AGGREGATIONS
    # --------------------------------------------------
    print("🔹 STEP 4: AQI AGGREGATIONS")

    run_hourly_aqi()
    run_daily_aqi()
    run_monthly_aqi()
    run_quarterly_aqi()
    run_yearly_aqi()

    print("\n🎉 FULL PIPELINE COMPLETED SUCCESSFULLY 🎉\n")


if __name__ == "__main__":
    main()
