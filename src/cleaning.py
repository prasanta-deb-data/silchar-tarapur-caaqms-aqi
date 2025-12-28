import pandas as pd
import os

# =====================================================
# PATHS
# =====================================================
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROCESSED_DIR = os.path.join(PROJECT_ROOT, "data", "processed")

INPUT_FILE = os.path.join(PROCESSED_DIR, "ingested_raw_2023_2025.csv")
OUTPUT_FILE = os.path.join(PROCESSED_DIR, "cleaned_caaqms_2023_2025.csv")

# =====================================================
# HELPERS
# =====================================================
def coalesce(df, primary, secondary):
    if primary in df.columns and secondary in df.columns:
        df[primary] = df[primary].combine_first(df[secondary])
        df.drop(columns=[secondary], inplace=True)
    return df


# =====================================================
# CLEANING
# =====================================================
def run_cleaning():
    print("🧹 Running cleaning step")

    # Read ingested data
    df = pd.read_csv(
        INPUT_FILE,
        low_memory=False
    )

    # -------------------------------------------------
    # Ensure datetime (CRITICAL)
    # -------------------------------------------------
    df["datetime"] = pd.to_datetime(df["datetime"], errors="coerce")

    # Drop rows with invalid datetime BEFORE interpolation
    df = df.dropna(subset=["datetime"])

    # Sort & de-duplicate datetime
    df = df.sort_values("datetime")
    df = df.drop_duplicates(subset=["datetime"], keep="first")

    # -------------------------------------------------
    # Merge equivalent CSV / Excel columns
    # -------------------------------------------------
    column_pairs = [
        ("pm25", "pm25_ugm3"),
        ("pm10", "pm10_ugm3"),
        ("no2", "no2_ugm3"),
        ("so2", "so2_ugm3"),
        ("co", "co_mgm3"),
        ("nh3", "nh3_ugm3"),
        ("ozone", "ozone_ugm3"),
        ("at", "at_c"),
        ("ws", "ws_ms"),
        ("wd", "wd_deg"),
        ("rf", "rf_mm"),
        ("sr", "sr_wmt2"),
    ]

    for p, s in column_pairs:
        df = coalesce(df, p, s)

    # -------------------------------------------------
    # Keep only required columns
    # -------------------------------------------------
    keep_cols = [
        "datetime",
        "pm25", "pm10", "no2", "so2",
        "co", "nh3", "ozone",
        "at", "rh", "ws", "wd", "rf", "sr"
    ]

    df = df[[c for c in keep_cols if c in df.columns]]

    # -------------------------------------------------
    # Convert numeric columns
    # -------------------------------------------------
    for col in df.columns:
        if col != "datetime":
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # -------------------------------------------------
    # Time-based interpolation (SAFE NOW)
    # -------------------------------------------------
    df = df.set_index("datetime")

    interpolate_cols = ["pm25", "pm10", "no2", "so2", "co", "nh3"]
    interpolate_cols = [c for c in interpolate_cols if c in df.columns]

    df[interpolate_cols] = df[interpolate_cols].interpolate(
        method="time",
        limit=3
    )

    df = df.reset_index()

    # -------------------------------------------------
    # Save output
    # -------------------------------------------------
    df.to_csv(OUTPUT_FILE, index=False)

    print("✅ Cleaning completed successfully")
    print(f"📁 Output saved at: {OUTPUT_FILE}")
    print(f"📊 Final shape: {df.shape}")

    return df


if __name__ == "__main__":
    run_cleaning()
