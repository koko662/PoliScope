# PoliScope — Product Requirements Document (PRD)

## 1. Product Overview & Vision

**PoliScope** is a predictive modeling and geopolitical risk intelligence platform. Its mission is to transform complex macroeconomic and governance time-series data into accessible, real-time risk scores, interactive forecasts, and comparative insights.

### Value Proposition:
- **Instant Global Situational Awareness**: Understand institutional stability shifts across 40+ countries at a glance.
- **Explainable Machine Learning**: Democratize predictive modeling by exposing feature importances, scenario simulation dials, and model residual benchmarks.
- **Self-Service Pipeline**: Allow analysts to upload their own datasets and instantly re-hydrate the entire intelligence dashboard.

---

## 2. Target Personas

| Persona | Role | Primary Objective | Key Value Derived |
| :--- | :--- | :--- | :--- |
| **Dr. Elena Vance** | Senior Geopolitical Risk Analyst | Assess sovereign and supply-chain vulnerability for strategic investments. | Early-warning alerts, 5-year trend deltas, and multi-country comparison matrix. |
| **Kiran Sharma** | Macroeconomic Policy Researcher | Evaluate the structural impact of inflation shocks and unemployment on state stability. | What-if scenario simulator with preset macroeconomic stress tests (Recession, Inflation Shock). |
| **Marcus Reed** | Academic / Data Scientist | Validate model performance against historical baselines and audit data quality. | Transparent Model Evaluation page (MAE, RMSE, R² scores, predicted vs. actual distributions). |
| **Priya Nair** | Investigative Journalist | Craft data-driven stories on governance declines and regional instability patterns. | Easy export of high-res chart PNGs, custom CSV downloads, and deep-link sharing. |

---

## 3. Detailed Functional Requirements

### 3.1 Module 1: Global Overview (`#p-global`)
- **FR-1.1 Summary Hero**: Display total countries tracked, global average stability score, count of high-risk and low-risk countries, and dynamic NLP summary sentence.
- **FR-1.2 Risk Donut & Distribution**: Interactive doughnut chart breaking down risk distribution (`bad`, `wa`, `ok`), with click-to-filter capability.
- **FR-1.3 Continuous Stability Scale**: Continuous dot-strip mapping all countries along $[-2.5, +2.5]$, featuring flag avatars, collision-avoidance stacking, and hover tooltips.
- **FR-1.4 Longitudinal Global Trend**: Line chart tracking global median and middle-half interquartile range (IQR) from 1996 to present.
- **FR-1.5 Movers & Extremes**: Real-time list of top 5 improving and declining nations with inline sparklines and delta values.
- **FR-1.6 Early-Warning Alert System**: Automatically flag countries entering high risk, exhibiting sharp declines ($\Delta \le -0.35$ over 5 years), or suffering inflation spikes ($\ge 20\%$).
- **FR-1.7 Searchable Country Directory**: Filterable directory with search by name/code, risk-level chips, regional dropdown, 7 sort criteria, and toggle between Table and Card views.

### 3.2 Module 2: Country Explorer (`#p-explorer`)
- **FR-2.1 Hero Banner**: Display country name, ISO code, flag, year range slider (1996–2023), watchlist star toggle, and compare shortcut button.
- **FR-2.2 Executive Summary Card**: Generate automated textual briefing identifying relative rank, trajectory description, and the primary driving economic indicator.
- **FR-2.3 KPI Metric Cards**: Interactive cards displaying Political Stability, GDP/capita, Inflation, and Unemployment with YoY deltas and micro sparklines.
- **FR-2.4 Multi-Indicator Trend Canvas**: Interactive Chart.js line chart with single-indicator tabs or indexed view (base year = 100), risk zones, and historical crisis markers (Post-9/11, 2008 Financial Crisis, COVID-19).
- **FR-2.5 Relative Positioning Radar**: 5-axis percentile radar chart comparing the target nation against the global peer median.
- **FR-2.6 Data Quality & Tabular Export**: Data hygiene summary notes and 10-year data table with CSV export.

### 3.3 Module 3: Trends & Comparative Analysis (`#p-trends`)
- **FR-3.1 Multi-Country Overlays**: Superimpose up to 3 comparison nations or enable "Use all countries" pooling mode.
- **FR-3.2 Pearson Correlation Heatmap**: Compute and render a $5\times 5$ correlation matrix across Stability, GDP, Inflation, Unemployment, and Population.
- **FR-3.3 Scatter Analysis with OLS**: Scatter plot comparing Stability against any selected economic variable with an automated ordinary least squares (OLS) trendline.
- **FR-3.4 Country $\times$ Year Heatmap Matrix**: Comprehensive color-coded matrix across all nations and years.

### 3.4 Module 4: Prediction Engine & What-If Simulator (`#p-predict`)
- **FR-4.1 Horizon & Model Configuration**: Select prediction target year (1–3 years ahead) and algorithm (Random Forest vs. Linear Regression).
- **FR-4.2 What-If Shock Dialing**: Sliders for Inflation shift ($-10$ to $+20$ pp), Unemployment shift ($-5$ to $+10$ pp), and GDP change ($-30\%$ to $+30\%$).
- **FR-4.3 Macro Shock Presets**: One-click preset triggers for *Recession*, *Inflation Shock*, *Strong Growth*, and *Neutral*.
- **FR-4.4 Gauge & Forecast Chart**: Visual needle gauge with animated score display and 15-year history + 3-year projection with shaded RMSE uncertainty bands.
- **FR-4.5 Pinned Scenarios**: Pin and compare multiple simulated scenario runs side-by-side with CSV download.

### 3.5 Module 5: Compare Countries (`#p-compare`)
- **FR-5.1 Multi-Nation Selector**: Support side-by-side comparison of 2 to 4 countries with distinct color coding.
- **FR-5.2 Comparative Visualizations**: Synchronized time-series chart, multi-country radar chart, and detailed metric comparison table highlighting best values in green.

### 3.6 Module 6: Model Evaluation (`#p-eval`)
- **FR-6.1 Benchmark KPIs**: Display MAE, RMSE, and $R^2$ Score for the optimal model.
- **FR-6.2 Model Comparison Table**: Benchmark Random Forest vs. Linear Regression baseline on unseen test years (2018–2023).
- **FR-6.3 Predicted vs. Actual Plot**: Scatter plot with a diagonal $y=x$ ideal fit reference line.
- **FR-6.4 Residual & Temporal Diagnostics**: Residual error histogram and annual RMSE trend across test years.

### 3.7 Module 7: Data Pipeline & Ingestion (`#p-data`)
- **FR-7.1 Drag-and-Drop Uploader**: Accept multiple `.csv`, `.tsv`, or `.txt` files with automated parsing.
- **FR-7.2 Schema Autodetection**: Automatically detect World Bank Wide format or Tidy Long format.
- **FR-7.3 Ingestion Workflow**: Execute 8-stage pipeline with visual status stepper and progress bar.
- **FR-7.4 Data Hygiene Profiler**: Report total entities, imputed values, duplicate cells merged, dropped records, and coverage percentages.
- **FR-7.5 Demo Reset**: Instant one-click restore to default baseline dataset.

---

## 4. Non-Functional Requirements

### 4.1 Performance & Responsiveness
- **Initial Load Time**: $< 500\text{ms}$ on standard broadband (zero build dependencies, single cached HTML file).
- **Render Latency**: All chart redraws and filter operations must complete within $\le 60\text{ms}$ (60 FPS benchmark).
- **Memory Footprint**: Client runtime memory should remain below $120\text{MB}$ under full operation.

### 4.2 Usability & Accessibility
- **Full Keyboard Navigation**: Every action accessible via shortcuts (`Ctrl+K`, `1–8`, `T`, `,`, `/`, `Esc`).
- **Screen Reader Support**: Semantic ARIA tags (`aria-live`, `aria-label`, `aria-pressed`, `aria-sort`) on all tables, filters, and dynamic outputs.
- **Contrast Ratios**: All text and critical UI elements must achieve WCAG 2.1 AA compliance ($\ge 4.5:1$ contrast ratio).

### 4.3 Portability & Reliability
- **Offline First**: All core exploration, simulation, and pipeline features operate 100% offline once downloaded.
- **Cross-Browser Compatibility**: Support Chrome 110+, Safari 16+, Firefox 115+, and Edge 110+.
- **Zero Server Overhead (Client Mode)**: Requires no active backend server or runtime container to explore or demonstrate.
