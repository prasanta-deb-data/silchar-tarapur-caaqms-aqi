import pandas as pd
import os

# =====================================================
# PATHS
# =====================================================
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(PROJECT_ROOT, "data", "raw")
PROCESSED_DIR = os.path.join(PROJECT_ROOT, "data", "processed")

CSV_2023 = "Raw_data_1Hr_2023_site_5684_Tarapur_Silchar_PCBA_1Hr.csv"
EXCEL_2024 = "site_568420251225194315_2024.xlsx"
EXCEL_2025 = "site_568420251225192540_2025.xlsx"

OUTPUT_FILE = os.path.join(PROCESSED_DIR, "ingested_raw_2023_2025.csv")

# =====================================================
# READERS
# =====================================================
def read_csv_2023(path):
    df = pd.read_csv(path)
    df["datetime"] = pd.to_datetime(df["Timestamp"], errors="coerce")
    return df


def read_excel_2024_2025(path):
    df = pd.read_excel(path, skiprows=16)

    from_col = next(c for c in df.columns if "from" in c.lower())
    to_col = next(c for c in df.columns if "to" in c.lower())

    from_date = pd.to_datetime(df[from_col], errors="coerce").dt.normalize()
    to_parsed = pd.to_datetime(df[to_col], errors="coerce")

    df["datetime"] = to_parsed

    time_only = to_parsed.dt.normalize() == pd.Timestamp("1900-01-01")
    df.loc[time_only, "datetime"] = (
        from_date[time_only]
        + pd.to_timedelta(to_parsed[time_only].dt.hour.fillna(0), unit="h")
        + pd.to_timedelta(to_parsed[time_only].dt.minute.fillna(0), unit="m")
    )

    return df


def standardize_columns(df):
    df.columns = (
        df.columns.str.strip().str.lower()
        .str.replace(" ", "_")
        .str.replace(".", "", regex=False)
        .str.replace("(", "", regex=False)
        .str.replace(")", "", regex=False)
        .str.replace("µ", "u", regex=False)
        .str.replace("³", "3", regex=False)
        .str.replace("%", "", regex=False)
        .str.replace("/", "", regex=False)
    )
    return df


# =====================================================
# INGESTION
# =====================================================
def run_ingestion():
    print("🚀 Running ingestion step")

    df_2023 = read_csv_2023(os.path.join(RAW_DIR, CSV_2023))
    df_2024 = read_excel_2024_2025(os.path.join(RAW_DIR, EXCEL_2024))
    df_2025 = read_excel_2024_2025(os.path.join(RAW_DIR, EXCEL_2025))

    df = pd.concat([df_2023, df_2024, df_2025], ignore_index=True)
    df = standardize_columns(df)
    df = df.sort_values("datetime")

    os.makedirs(PROCESSED_DIR, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)

    print(f"✅ Ingestion completed")
    print(f"📁 Output saved at: {OUTPUT_FILE}")
    print(f"📊 Shape: {df.shape}")

    return df


if __name__ == "__main__":
    run_ingestion()
