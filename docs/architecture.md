# PoliScope — System Architecture Documentation

## 1. System Overview

**PoliScope** is an end-to-end predictive analytics and geopolitical intelligence platform designed to forecast and monitor political instability across the globe. The system synthesizes multidimensional macroeconomic, demographic, and governance indicators into risk scores, predictive horizons, and interactive analytical visualisations.

PoliScope is currently implemented as a self-contained, high-performance client-side application in [`Poliscope_dashboard.html`](file:///c:/Users/sande/OneDrive/Desktop/PoliScope/Poliscope_dashboard.html), engineered with an abstraction layer (`API` object) allowing seamless transition to a full-stack Django architecture with Django Templates and scikit-learn.

```mermaid
graph TD
    subgraph Data Layer
        WGI[Worldwide Governance Indicators - WGI]
        WDI[World Development Indicators - WDI]
        ACLED[Conflict & Event Data - ACLED / GDELT]
        LocalCSV[Client-Side CSV Uploads Wide / Tidy]
    end

    subgraph Data Pipeline Engine
        Ingest[CSV Parser & Format Sniffer]
        Norm[Entity Normalization & Deduplication]
        Impute[Linear Interpolation & Missing Value Imputation]
        Outlier[IQR Outlier Detection]
        FeatureEng[Lag-1 Feature Engineering t to t+1]
    end

    subgraph Model & Analytical Layer
        LinReg[Linear Regression Baseline Model]
        RandForest[Random Forest Regressor]
        ScenarioSim[What-If Scenario Shift Simulator]
        MetricsEngine[Evaluation Engine: RMSE, MAE, R²]
    end

    subgraph Presentation & Interaction Layer
        State[Global Reactive State Engine]
        Router[Hash-based Deep Link Router]
        Views[Page Controllers: Global, Explorer, Trends, Predict, Compare, Eval, Data, Method]
        Charts[Chart.js Custom Plugin Renderers]
    end

    Data Layer --> Ingest
    Ingest --> Norm --> Impute --> Outlier --> FeatureEng
    FeatureEng --> Model & Analytical Layer
    Model & Analytical Layer --> State
    State --> Views --> Charts
```

---

## 2. Component Architecture

### 2.1 Layered Structure

```
+---------------------------------------------------------------------------------+
|                               Presentation Layer                                |
|  - Sidebar Navigation (Desktop / Mobile Dock / Tablet Rail)                     |
|  - Dynamic Header: Live Search (Ctrl+K), Geo-locator, Quick Actions, Settings   |
|  - 7 Active Pages: Global, Explorer, Trends, Predict, Compare, Eval, Data, Method|
+---------------------------------------------------------------------------------+
|                                 State Manager                                   |
|  - Active Country (S.c), Year Range [S.from, S.to], Active Metric Tab (S.tab)   |
|  - Watchlist Store (localStorage: ps-wl)                                        |
|  - Pinned Scenarios Store (localStorage: ps-pins)                               |
|  - UI Configuration & Display Settings (localStorage: ps-ui)                    |
|  - Deep Link Hash Synchronization (#page/country/from-to)                       |
+---------------------------------------------------------------------------------+
|                            Analytical & Model Layer                             |
|  - Synthetic Deterministic Seed Data Generator (Mulberry32 PRNG)                |
|  - Real-time What-If Sensitivity Simulator (API.predict)                        |
|  - Feature Importance Estimator (API.importance)                                |
|  - Residual & Accuracy Evaluator (API.evalData)                                 |
+---------------------------------------------------------------------------------+
|                            Data Processing Pipeline                             |
|  - RFC 4180 CSV / TSV Streaming Parser                                          |
|  - Heuristic Schema Detector (World Bank Wide vs Tidy Long format)              |
|  - Temporal Linear Interpolation (`fill()`)                                     |
|  - Metric Outlier Flagging (3x IQR bounds)                                      |
+---------------------------------------------------------------------------------+
```

---

## 3. Data Flow & Lifecycles

### 3.1 Initial Load & Geolocation Flow
1. **Font & CSS Token Initialization**: Root CSS custom properties established; Exo & Jura fonts fetched.
2. **Initial State Determination**:
   - URL hash parsed (`#page/country/from-to`).
   - If missing, client timezone or `navigator.languages` maps to ISO-2 country code (`window.ISO2` mapping).
   - High-accuracy GPS reverse geocoding attempted through `https://api.bigdatacloud.net` with distance fallback (`km()` Haversine algorithm).
3. **Data Hydration**: Seed dataset (`RAW` string containing 40+ countries and key metrics) inflated into `DB` time-series records via seed-deterministic PRNG `mb()`.
4. **Initial Render**: Page skeleton display triggered, followed by chart mounts and count-up animations.

### 3.2 What-If Scenario Prediction Lifecycle
```mermaid
sequenceDiagram
    participant User
    participant PredictUI as Prediction Panel
    participant Simulator as API.predict()
    participant Gauges as Gauge & Trend Renderers
    participant Storage as localStorage (ps-pins)

    User->>PredictUI: Select Country + Horizon Year + Shift Sliders (Inflation, GDP, Unemployment)
    PredictUI->>Simulator: Call predict(country, year, model, deltaOffsets)
    Simulator->>Simulator: Extract latest year baseline L(t-1)
    Simulator->>Simulator: Apply non-linear decay (1 - 0.04*h) & sensitivity function g(i, u, gdp)
    Simulator-->>PredictUI: Return predicted score (float [-2.5, +2.5])
    PredictUI->>Gauges: Update Risk Badge, Needle Gauge, & 15y+3y Forecast Canvas
    User->>PredictUI: Click "Pin result to compare"
    PredictUI->>Storage: Store serialized scenario snapshot
```

---

## 4. Analytical Data Schema

### 4.1 Internal Record Representation (`DB[countryCode]`)
Every country maps to an ordered array of annual observation records:
```typescript
interface CountryYearRecord {
  y: number;         // Year (e.g. 1996 - 2023)
  stab: number;      // Political Stability Index [-2.5 to +2.5] (WGI)
  gdp: number;       // GDP per capita in current USD (WDI)
  inf: number;       // Annual Inflation rate % (CPI)
  unemp: number;     // Unemployment rate %
  pop: number;       // Total Population in Millions
  popg: number;      // Population growth rate % YoY
}
```

### 4.2 Country Registry Entry (`LIST`)
```typescript
interface CountryMeta {
  code: string;      // ISO-3 country code (e.g., 'NPL', 'USA')
  name: string;      // Full display name (e.g., 'Nepal', 'United States')
  flag: string;      // Unicode emoji flag
}
```

### 4.3 Risk Classification Matrix
| Risk Level | Lower Bound | Upper Bound | Color Code | System Variable |
| :--- | :--- | :--- | :--- | :--- |
| **High Risk** | $-\infty$ | $< -0.75$ | `#b83a3a` / `#ef4444` | `var(--bad)` |
| **Moderate Risk** | $\ge -0.75$ | $< +0.25$ | `#c98a1b` / `#f59e0b` | `var(--wa)` |
| **Low Risk** | $\ge +0.25$ | $+\infty$ | `#2f7d57` / `#10b981` | `var(--ok)` |

---

## 5. Client-Side Machine Learning & Simulation Logic

### 5.1 Sensitivity Function $g(i, u, \text{gdp})$
The analytical response equation models the marginal impact of economic stress factors on institutional stability:
$$g(i, u, \text{gdp}) = -0.012 \cdot (i - 4) - 0.008 \cdot (u - 6) + 0.12 \cdot \log_{10}\left(\frac{\text{gdp}}{10000}\right)$$
- Baseline anchors: Inflation anchor at $4\%$, Unemployment anchor at $6\%$, GDP per capita base at $\$10,000$.
- Downside drag increases linearly with hyperinflation and unemployment shocks; prosperity buffering scales logarithmically with income per capita.

### 5.2 Horizon Projection Formula
$$\hat{S}_{t+h} = S_t \cdot (1 - 0.04 \cdot h) + k \cdot [g(i_{t}, u_{t}, \text{gdp}_{t}) - g(i_{\text{base}}, u_{\text{base}}, \text{gdp}_{\text{base}})] + \epsilon_{\text{model}}$$
Where $k = 0.75$ for Random Forest and $k = 1.0$ for Linear Regression.

---

## 6. Target Backend Integration Architecture

When transitioning from the demo client simulator to a production microservice backend, the JavaScript `API` object maps directly to the following REST/gRPC endpoints:

```
[ Frontend Client (Django Templates + Vanilla JS) ]
       |
       v  HTTP / JSON / Template Context
+-------------------------------------------------------------+
|                     Django Backend (MVT)                    |
+-------------------------------------------------------------+
| GET  /                           -> DashboardView (Template)|
| GET  /api/countries/             -> List all tracked nations |
| GET  /api/series/<str:code>/     -> Fetch historical panel   |
| POST /api/predict/               -> Run scikit-learn models  |
| GET  /api/eval-data/             -> Benchmark metrics & eval |
| POST /api/upload-csv/            -> Process bulk raw CSVs    |
+-------------------------------------------------------------+
       |
       v
+-------------------------------------------------------------+
|                     Model & Data Store                      |
|  - PostgreSQL / TimescaleDB (Time-series data)              |
|  - Scikit-learn / XGBoost model artifacts (.joblib / ONNX)  |
|  - Celery / Redis worker for background ingestion & retraining|
+-------------------------------------------------------------+
```
