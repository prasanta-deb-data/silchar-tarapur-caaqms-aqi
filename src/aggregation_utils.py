import pandas as pd
import numpy as np

# =====================================================
# GENERIC AGGREGATION FUNCTION
# =====================================================
def aggregate_aqi(df, freq, label):
    """
    freq:
      'H'  → hourly
      'D'  → daily
      'M'  → monthly
      'Q'  → quarterly
      'Y'  → yearly
    """

    df = df.copy()
    df = df.set_index("datetime")

    grouped = df.resample(freq)

    out = grouped.agg(
        cpcb_aqi=("aqi", "max"),
        calculated_aqi=("aqi", "mean")
    ).reset_index()

    out["cpcb_aqi"] = out["cpcb_aqi"].round().astype("Int64")
    out["calculated_aqi"] = out["calculated_aqi"].round().astype("Int64")

    out.rename(columns={"datetime": label}, inplace=True)

    return out
