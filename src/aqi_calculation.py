import pandas as pd
import numpy as np   # ✅ FIX
import os

from aqi_utils import calculate_subindex, CPCB_BREAKPOINTS, assign_aqi_category

# =====================================================
# PATHS
# =====================================================
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT = os.path.join(PROJECT_ROOT, "data", "processed", "cleaned_caaqms_2023_2025.csv")
OUTPUT = os.path.join(PROJECT_ROOT, "data", "processed", "cpcb_aqi_2023_2025.csv")

# =====================================================
# MAIN AQI CALCULATION
# =====================================================
def run_aqi_calculation():
    print("📊 Running CPCB AQI calculation")

    if not os.path.exists(INPUT):
        raise FileNotFoundError("❌ Cleaned data not found. Run cleaning.py first.")

    df = pd.read_csv(INPUT, parse_dates=["datetime"])

    # ---------------------------------------------
    # Sub-index calculation
    # ---------------------------------------------
    for pol, bp in CPCB_BREAKPOINTS.items():
        if pol in df.columns:
            df[f"{pol}_subindex"] = df[pol].apply(
                lambda x: calculate_subindex(x, bp)
            )

    sub_cols = [c for c in df.columns if c.endswith("_subindex")]

    # ---------------------------------------------
    # CPCB AQI rule
    # ---------------------------------------------
    df["valid_pollutants"] = df[sub_cols].notna().sum(axis=1)

    df["aqi"] = df[sub_cols].max(axis=1)
    df.loc[df["valid_pollutants"] < 3, "aqi"] = np.nan

    # Whole number AQI
    df["aqi"] = df["aqi"].round()

    df["aqi_category"] = df["aqi"].apply(
        lambda x: assign_aqi_category(x) if not pd.isna(x) else np.nan
    )

    # ---------------------------------------------
    # Save output
    # ---------------------------------------------
    df.to_csv(OUTPUT, index=False)

    print("✅ CPCB AQI calculated successfully")
    print(f"📁 Output saved at: {OUTPUT}")
    print(f"📊 Shape: {df.shape}")

    return df


if __name__ == "__main__":
    run_aqi_calculation()
