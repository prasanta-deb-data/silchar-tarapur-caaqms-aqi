import pandas as pd
import numpy as np
import os

# =====================================================
# PROJECT PATHS
# =====================================================
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(PROJECT_ROOT, "data", "raw")

CSV_2023 = "Raw_data_1Hr_2023_site_5684_Tarapur_Silchar_PCBA_1Hr.csv"
EXCEL_2024 = "site_568420251225194315_2024.xlsx"
EXCEL_2025 = "site_568420251225192540_2025.xlsx"

# =====================================================
# LOAD RAW FILES (RAW – NO TRANSFORM)
# =====================================================
def load_raw_files():
    df_2023 = pd.read_csv(os.path.join(RAW_DIR, CSV_2023))
    df_2024 = pd.read_excel(os.path.join(RAW_DIR, EXCEL_2024), skiprows=16)
    df_2025 = pd.read_excel(os.path.join(RAW_DIR, EXCEL_2025), skiprows=16)
    return df_2023, df_2024, df_2025

# =====================================================
# RAW EDA FUNCTIONS
# =====================================================
def basic_structure(df, year):
    print(f"\n===== {year} BASIC STRUCTURE =====")
    print("Shape:", df.shape)
    print("Columns:\n", list(df.columns))


def datetime_check_csv(df):
    print("\n===== 2023 CSV DATETIME CHECK =====")
    df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors="coerce")
    print("Datetime preview:")
    print(df["Timestamp"].head())
    print("Time difference counts:")
    print(df["Timestamp"].diff().value_counts().head())


def missing_analysis(df, year):
    print(f"\n===== {year} MISSING VALUES (%) =====")
    print((df.isna().mean() * 100).sort_values(ascending=False).head(15))


def invalid_value_check(df, year):
    print(f"\n===== {year} INVALID VALUE CHECK (-999) =====")
    numeric_cols = df.select_dtypes(include="number")
    print((numeric_cols == -999).sum().sort_values(ascending=False).head(15))


def dtype_check(df, year):
    print(f"\n===== {year} DATA TYPES =====")
    print(df.dtypes)


# =====================================================
# MAIN RAW EDA RUNNER
# =====================================================
def run_raw_eda():
    df_2023, df_2024, df_2025 = load_raw_files()

    # Basic structure
    basic_structure(df_2023, "2023 CSV")
    basic_structure(df_2024, "2024 Excel")
    basic_structure(df_2025, "2025 Excel")

    # Datetime validation
    datetime_check_csv(df_2023)

    # Data types
    dtype_check(df_2023, "2023")
    dtype_check(df_2024, "2024")

    # Missing values
    missing_analysis(df_2023, "2023")
    missing_analysis(df_2024, "2024")

    # Invalid values
    invalid_value_check(df_2023, "2023")
    invalid_value_check(df_2024, "2024")

    print("\n✅ RAW DATA EDA COMPLETED SUCCESSFULLY")


# =====================================================
# EXECUTION
# =====================================================
if __name__ == "__main__":
    run_raw_eda()
