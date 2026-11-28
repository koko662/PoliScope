# 📁 PoliScope Sovereign Datasets Directory

This directory contains standardized, clean datasets for macroeconomic and political stability analysis across 43+ sovereign nations.

---

## 📑 File Inventory

| File Name | Format | Coverage | Contents |
| :--- | :--- | :--- | :--- |
| **[`all_countries_complete_dataset_1996_2024.csv`](all_countries_complete_dataset_1996_2024.csv)** | Tidy Long | 43 countries · 1996–2024 (1,057 rows) | **Master Dataset:** Includes all 6 indicators: Political Stability, GDP/capita, Inflation, Unemployment, Population, Population Growth. |
| **[`worldbank_wgi_political_stability.csv`](worldbank_wgi_political_stability.csv)** | World Bank Wide | 43 countries · 1996–2024 | **WGI Target Series:** Official World Bank continuous stability index (`GOV_WGI_PV.EST`, range $-2.5$ to $+2.5$). |
| **[`worldbank_wdi_macroeconomic_series.csv`](worldbank_wdi_macroeconomic_series.csv)** | Tidy Long | 43 countries · 1996–2024 | **WDI Macroeconomic Drivers:** GDP per capita, Inflation rate, Unemployment rate, Population total, Population growth rate. |
| **[`nepal_in_depth_macro_stability.csv`](nepal_in_depth_macro_stability.csv)** | Tidy Long | Nepal (NPL) · 1996–2024 | **Nepal Case Study:** Complete 28-year longitudinal series covering conflict, peace accord, earthquake, and post-pandemic recovery. |
| **[`sample_upload_template.csv`](sample_upload_template.csv)** | Tidy Long | Starter rows (NPL, IND, USA) | **Upload Template:** Pre-formatted CSV structure for testing custom data uploads via the PoliScope Data Pipeline. |

---

## 🚀 How to Ingest Any of These Files

1. Open PoliScope in your browser: **[http://127.0.0.1:8000/#data](http://127.0.0.1:8000/#data)** (Data Pipeline tab).
2. Drag and drop any of the `.csv` files from this `data/` folder into the **"Drop CSV files here"** box.
3. Click **`▶ Run Pipeline`**.
4. The automated engine will parse, clean, impute missing observations, and immediately update the live dashboard!
