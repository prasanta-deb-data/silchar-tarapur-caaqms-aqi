# Silchar–Tarapur CAAQMS AQI Analysis (2023–2025)

## 📌 Project Overview
This project presents an end-to-end air quality analysis for the **Silchar–Tarapur CAAQMS**
station using real-world hourly monitoring data (2023–2025). The analysis focuses on
**data quality validation, CPCB-compliant AQI computation, temporal trend analysis,
meteorological influence, extreme pollution risk, and regulatory compliance assessment**.

The project is designed using a **modular, production-style Python pipeline** and delivers
analysis outputs suitable for **regulatory reporting, dashboards, and decision-making**.

---

## 🏭 Station & Data Details
- **Station:** Silchar–Tarapur, PCBA  
- **Agency:** Envea India Pvt. Ltd.  
- **Data Frequency:** Hourly  
- **Period Covered:** 2023–2025  
- **Data Sources:** CSV & Excel (CAAQMS raw outputs)

---

## 🗂 Project Architecture
silchar-tarapur-caaqms-aqi/
│
├── data/
│ ├── raw/ # Original CAAQMS files
│ └── processed/ # Cleaned & AQI-ready datasets
│
├── notebooks/
│ ├── 01_data_quality_analysis.ipynb
│ ├── 02_aqi_trend_analysis.ipynb
│ ├── 03_meteorology_vs_aqi.ipynb
│ ├── 04_extreme_pollution_events.ipynb
│ └── 05_cpcb_compliance_analysis.ipynb
│
├── src/
│ ├── ingestion.py
│ ├── cleaning.py
│ ├── aqi_calculation.py
│ ├── extreme_pollution_events.py
│ └── main_pipeline.py
│
├── outputs/
│ ├── figures/ # Saved plots for reports & README
│ └── reports/ # CSV & markdown summaries
│
├── config/
│ └── config.yaml
│
├── README.md
├── requirements.txt
└── .gitignore

yaml
Copy code

---

## 🔄 Pipeline Workflow
1. **Ingestion:** Multi-format raw data ingestion (CSV + Excel)
2. **Cleaning:** Schema harmonization, type coercion, missing value handling
3. **AQI Calculation:** CPCB-compliant AQI + fallback calculated AQI
4. **Temporal Aggregation:** Hourly → Daily → Monthly → Quarterly → Yearly
5. **Analysis Modules:**
   - Data Quality & Availability
   - AQI Trends & Seasonality
   - Meteorological Impact
   - Extreme Pollution Events
   - CPCB Compliance Assessment

---

## 📊 Executive Visual Highlights

### 1️⃣ Data Quality & Availability
![Pollutant Availability](outputs/figures/pollutant_availability.png)

**Insight:**  
PM2.5 and PM10 exhibit the highest availability, making them the most reliable AQI drivers,
while gaseous pollutants show intermittent downtime.

---

### 2️⃣ Missing Data Pattern
![Missing Data Heatmap](outputs/figures/missing_data_heatmap.png)

**Insight:**  
Extended gaps indicate analyzer downtime rather than random transmission loss, reinforcing
the need for data-quality validation before AQI interpretation.

---

### 3️⃣ Daily & Monthly AQI Trends
![Daily AQI Trend](outputs/figures/daily_aqi_trend.png)  
![Monthly AQI Trend](outputs/figures/monthly_aqi_trend.png)

**Insight:**  
AQI variability is dominated by **seasonal and meteorological factors**, with higher values
during winter/post-monsoon and improved air quality during monsoon months.

---

### 4️⃣ Seasonal AQI Comparison
![Seasonal AQI](outputs/figures/seasonal_aqi_comparison.png)

**Insight:**  
Winter consistently shows the poorest air quality due to reduced dispersion, while monsoon
conditions significantly improve AQI through wet deposition.

---

### 5️⃣ Meteorological Influence
![AQI vs Wind Speed](outputs/figures/aqi_vs_wind_speed.png)

**Insight:**  
Low wind speeds strongly correlate with elevated AQI, highlighting the role of atmospheric
dispersion in pollution buildup.

---

### 6️⃣ Extreme Pollution Event Assessment
**Insight:**  
No sustained multi-day extreme pollution events (AQI ≥ 200 for ≥ 2 consecutive days) were
observed during 2023–2025, indicating that severe pollution episodes are short-lived rather
than persistent.

---

### 7️⃣ CPCB Compliance Summary
![CPCB Compliance](outputs/figures/cpcb_compliance_summary.png)

**Insight:**  
Most AQI exceedances fall within the **Moderate** category, with severe CPCB violations being
rare and year-wise compliance remaining broadly stable.

---

## ✅ Final Conclusions
- Air quality at Silchar–Tarapur is **largely compliant with CPCB standards**.
- AQI variability is primarily **meteorology-driven**, not indicative of long-term emission
  deterioration.
- Particulate matter dominates AQI due to higher data availability.
- Severe, sustained pollution episodes are **rare**, reducing extended public health risk.

---

## 🧠 Skills Demonstrated
- Environmental data analysis (CAAQMS, AQI, CPCB standards)
- Production-style Python pipelines
- Time-series & seasonal analysis
- Data quality & regulatory compliance assessment
- Analytical storytelling & reporting

---

## 🚀 Future Enhancements
- Power BI interactive dashboards
- Pollutant dominance during extreme events
- Forecasting & early-warning models
- Automated compliance alerts
