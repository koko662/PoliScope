<p align="center">
  <img src="docs/assets/banner.svg" alt="PoliScope — Macroeconomic Geopolitical Risk Intelligence" width="100%" />
</p>

<h2 align="center">See which countries are stable, why, and what happens when the economy gets shocked.</h2>

<p align="center">
  <b>28 years of data · 40+ countries · Explainable ML · Real-time what-if sliders · 100% Free & Open Source</b>
</p>

<p align="center">
  <a href="https://github.com/pycraft7/PoliScope/stargazers"><img src="https://img.shields.io/github/stars/pycraft7/PoliScope?style=for-the-badge&logo=github&color=24292e" alt="Stars" /></a>
  <img src="https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12+" />
  <img src="https://img.shields.io/badge/Django-6.1-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django 6.1" />
  <img src="https://img.shields.io/badge/scikit--learn-1.9-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="scikit-learn" />
  <a href="https://github.com/pycraft7/PoliScope/actions"><img src="https://img.shields.io/github/actions/workflow/status/pycraft7/PoliScope/ci.yml?branch=main&style=for-the-badge&logo=githubactions&logoColor=white&label=CI" alt="CI Status" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-4bb582.svg?style=for-the-badge" alt="MIT License" /></a>
</p>

<p align="center">
  <a href="#-the-problem"><b>Why PoliScope?</b></a> ·
  <a href="#-interactive-tour"><b>Interactive Tour</b></a> ·
  <a href="#-how-it-works"><b>How It Works</b></a> ·
  <a href="#-quick-start"><b>Quick Start</b></a> ·
  <a href="#-user-manual-how-to-load-data"><b>Data Loading Guide</b></a> ·
  <a href="#-api-for-developers"><b>API</b></a> ·
  <a href="#-model-limitations"><b>Limitations</b></a> ·
  <a href="#-contributing"><b>Contribute</b></a>
</p>

---

<!-- Real animated recording of PoliScope in dark mode dragging the What-If slider -->
<p align="center">
  <img src="docs/assets/demo.gif" alt="PoliScope What-If Simulation in Action: adjusting inflation shock and watching stability react in real time" width="100%" style="border-radius: 12px; box-shadow: 0 16px 36px rgba(0,0,0,0.4);" />
</p>

<p align="center">
  <i>⚡ Drag the sliders to simulate economic shocks in real time. The ML model recalculates stability scores, risk tiers, and driver weights instantly.</i>
</p>

---

## 💡 The Problem

Most sovereign risk models are locked behind **$20,000 corporate terminals** or buried in **90-page quarterly PDFs** that arrive six months too late. When a crisis strikes, it's almost impossible to ask basic questions like:

> *"What happens if inflation jumps +5 points in Nepal or Argentina next quarter?"*  
> *"Is this country's instability driven by unemployment, inflation, or long-term institutional decline?"*

**PoliScope turns static reports into an interactive playground.** Pick any nation and explore:

1. 📍 **Current Standings** — All 40+ countries plotted on one continuous stability scale (from high risk to low risk).
2. 📜 **Historical Context** — 28 years of institutional data with interactive crisis event tags (2008 Crash, COVID-19, regional conflicts).
3. 🔮 **Stress Testing** — Dial in custom macroeconomic shocks and watch machine learning forecast the stability fallout.

Built for **students, journalists, policy researchers, and analysts** who want to explore data firsthand.

---

## 📸 Product Walkthrough

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <h4>🐝 Continuous Sovereign Spectrum</h4>
      <p>No arbitrary ranking tables. Every tracked sovereign state is mapped on the World Bank's Worldwide Governance Indicator (WGI) continuous scale.</p>
      <img src="docs/assets/beeswarm_spectrum.png" alt="Beeswarm Risk Spectrum" width="100%" style="border-radius: 8px;" />
    </td>
    <td width="50%" valign="top">
      <h4>🕸️ Multi-Country Radar Comparison</h4>
      <p>Overlay up to 4 countries simultaneously. Compare stability trajectories side by side against the regional peer median.</p>
      <img src="docs/assets/compare_hero.png" alt="Country Compare & Radar Benchmark" width="100%" style="border-radius: 8px;" />
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🔍 Longitudinal Country Explorer</h4>
      <p>Dive deep into individual national profiles: GDP per capita, inflation, and unemployment trajectories paired with historical crisis milestones.</p>
      <img src="docs/assets/explorer_hero.png" alt="Country Explorer Timeline" width="100%" style="border-radius: 8px;" />
    </td>
    <td width="50%" valign="top">
      <h4>⚡ Global Early-Warning Monitor</h4>
      <p>Instant breakdown of sovereign risk tiers: high risk (&lt; -0.75), moderate risk, and low risk (&ge; +0.25) with 5-year trend momentum indicators.</p>
      <img src="docs/assets/dashboard_hero.png" alt="Global Overview Dashboard" width="100%" style="border-radius: 8px;" />
    </td>
  </tr>
</table>

---

## ✨ Features at a Glance

| Module | What You Can Do | Key Insights |
| :--- | :--- | :--- |
| 🌍 **Global Overview** | Interactive beeswarm spectrum and regional risk aggregates | Spot sudden movers and early-warning alerts across 41 countries |
| 🔍 **Country Explorer** | Comprehensive 1996–2023 history with annotated crisis flags | Trace how past events (2008 crisis, COVID-19) altered trajectory |
| 📈 **Trends & Analysis** | 5×5 correlation matrix and OLS regression scatterplots | Disentangle whether inflation or unemployment hurts stability more |
| 🤖 **Prediction Engine** | Interactive stress-testing with Random Forest & linear regressors | Apply custom shocks (+5% inflation, -10% GDP) and see projected delta |
| ⚖️ **Country Compare** | Side-by-side time series and multi-axis radar benchmarks | Benchmark countries against regional peer medians |
| 🎯 **Model Evaluation** | Full model transparency with MAE, RMSE, and R² scores | Honest out-of-sample metrics evaluated strictly on 2018–2023 |
| 📥 **Data Pipeline** | Upload custom CSVs with automated gap-filling and cleaning | Seamlessly test proprietary datasets without touching server code |

> **Accessibility & Design:** Built-in **Dark / Light mode**, custom color themes, **keyboard-first navigation**, and a clean **Print / PDF layout**.

---

## 🏗️ How It Works

<p align="center">
  <img src="docs/assets/architecture.svg" alt="PoliScope End-to-End Data Flow" width="100%" />
</p>

1. **Ingest** — Ingests 28 years of World Bank Worldwide Governance Indicators (WGI) and macroeconomic time series (WDI) for 40+ countries.
2. **Clean & Prepare** — Automatically identifies table structures, performs linear and spline interpolation for missing years, and winsorizes extreme macroeconomic outliers.
3. **Model & Forecast** — Random Forest and baseline OLS regressors learn non-linear relationships between inflation, unemployment, GDP, and political stability.
4. **Client-Side Render** — Zero page reloads. All charts render via Chart.js with responsive animations, tooltips, and instant updates.

---

## 🚀 Quick Start (Up in 60 Seconds)

**Prerequisites:** Python 3.12+ and Git installed on your system.

### 1. Clone & Enter the Repo
```bash
git clone https://github.com/pycraft7/PoliScope.git
cd PoliScope
```

### 2. Set Up a Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install & Launch
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)** in your browser. You're ready to explore! 🎉

### 🚀 Deploy to Render (1-Click Blueprint)

You can deploy PoliScope to Render with a single click using the included `render.yaml` Blueprint:

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/pycraft7/PoliScope)

Or connect your GitHub repository manually via the Render Dashboard:
1. Create a new **Web Service** on [Render](https://render.com).
2. Connect your `PoliScope` GitHub repository.
3. Set the **Build Command** to: `chmod +x build.sh && ./build.sh`
4. Set the **Start Command** to: `gunicorn poliscope_config.wsgi:application`
5. Click **Create Web Service**. The build script will automatically run migrations, collect static files with WhiteNoise, and pre-train the production ML models!

<details>
<summary><b>🛠️ Troubleshooting Common Setup Issues</b></summary>
<br/>

- **PowerShell blocks virtualenv activation:** Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and try activating again.
- **`python3: command not found`:** On Windows, type `python` instead of `python3`.
- **Port 8000 is busy:** Start on another port with `python manage.py runserver 8080`.

</details>

---

## 📥 User Manual: How to Load & Ingest Data

PoliScope is engineered to ingest, clean, and model sovereign data from multiple sources. This comprehensive manual details the **required indicators**, **how to extract them from the World Bank DataBank portal**, and the **four available ingestion methods**.

---

### 📊 1. Data Inventory: Required Indicators Matrix

PoliScope coordinates **6 core longitudinal indicators** across its dashboard, statistical engines, and machine learning models:

| # | Indicator Name | World Bank Indicator Code | Source Database in DataBank | Used In Modules | Why It Matters | Official Direct Link |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Political Stability & Absence of Violence** *(Target)* | `GOV_WGI_PV.EST` / `PV.EST` | **Worldwide Governance Indicators (WGI)** | Global Overview, Country Explorer, Trends, Dossier | **Primary Target Metric:** Continuous index ($-2.5$ fragility to $+2.5$ resilience) representing institutional resilience against conflict. | [WGI Portal](https://databank.worldbank.org/source/worldwide-governance-indicators) · [Open Data (PV.EST)](https://data.worldbank.org/indicator/PV.EST) |
| **2** | **GDP per capita (current US$)** | `NY.GDP.PCAP.CD` | **World Development Indicators (WDI)** | Country Explorer, Prediction (What-If), Peer Radar, Dossier | Economic base capacity. Measured in current US$ and auto-converted to local currency on Dossiers. | [Open Data (NY.GDP.PCAP.CD)](https://data.worldbank.org/indicator/NY.GDP.PCAP.CD) |
| **3** | **Inflation, consumer prices (annual %)** | `FP.CPI.TOTL.ZG` | **World Development Indicators (WDI)** | Country Explorer, Prediction (What-If), Correlation Matrix | Purchasing power volatility. Key driver in macroeconomic stress-testing models. | [Open Data (FP.CPI.TOTL.ZG)](https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG) |
| **4** | **Unemployment, total (% of labor force)** | `SL.UEM.TOTL.ZS` | **World Development Indicators (WDI)** | Country Explorer, Prediction (What-If), Peer Radar | Labor market pressure and social friction indicator. | [Open Data (SL.UEM.TOTL.ZS)](https://data.worldbank.org/indicator/SL.UEM.TOTL.ZS) |
| **5** | **Population, total** | `SP.POP.TOTL` | **World Development Indicators (WDI)** | Country Explorer, Dossier Demographic Header | Demographic weighting and scale representation (auto-scaled to millions). | [Open Data (SP.POP.TOTL)](https://data.worldbank.org/indicator/SP.POP.TOTL) |
| **6** | **Population growth (annual %)** | `SP.POP.GROW` | **World Development Indicators (WDI)** | ML Feature Engineering, Demographic Momentum | Longitudinal demographic change rate. | [Open Data (SP.POP.GROW)](https://data.worldbank.org/indicator/SP.POP.GROW) |

> **💡 Understanding World Bank Databases:**  
> The World Bank separates its indicators across different DataBank portals:
> * **Worldwide Governance Indicators (WGI):** Contains 6 governance dimensions (Political Stability, Rule of Law, Corruption, Voice & Accountability, Regulatory Quality, Government Effectiveness).
> * **World Development Indicators (WDI):** Contains macroeconomic, demographic, and financial time-series (GDP, inflation, unemployment, population).

---

### 🌐 2. Method 1: Where & How to Download CSV from World Bank (Step-by-Step)

Follow this exact walkthrough to download the CSV files from the World Bank and upload them into PoliScope:

---

#### 📍 A. Downloading Political Stability (WGI Target Metric)
* **Portal URL:** 👉 **[https://databank.worldbank.org/source/worldwide-governance-indicators](https://databank.worldbank.org/source/worldwide-governance-indicators)**

| Step | Section to Click | What to Select | Notes |
| :-: | :--- | :--- | :--- |
| **1** | **Series** *(left menu)* | Type `Political Stability` in search box and check: <br/>☑️ **`Political Stability - Governance estimate (approx. -2.5 to +2.5)`** | **Code:** `PV.EST` / `GOV_WGI_PV.EST`<br/>⚠️ Do *not* select Percentile Rank or Standard Error. |
| **2** | **Country** *(left menu)* | Click **Country** (above Series) and check: <br/>☑️ **`Select all`** *(or check individual countries like Nepal, India, USA)* | Selects sovereign entities for analysis. |
| **3** | **Time** *(left menu)* | Click **Time** and check: <br/>☑️ **`Select all`** *(or select consecutive years 1996–2023)* | Longitudinal series across these years. |
| **4** | **Apply Changes** *(center)* | Click the blue **`Apply Changes`** button | Generates the real-time preview table on screen. |
| **5** | **Download Options** *(top right)* | Click **`Download options ▾`** in top-right corner ➔ Click **`CSV`** | Downloads the file to your computer. |

---

#### 📍 B. Downloading Macroeconomic Indicators (GDP, Inflation, Unemployment, Population)

You can download macroeconomic indicators using either of the two easy methods below:

##### Option B.1: 1-Click Download via World Bank Open Data (Fastest)
1. Click any of the direct **Open Data** links in the table above:
   * 💵 **GDP per capita:** [data.worldbank.org/indicator/NY.GDP.PCAP.CD](https://data.worldbank.org/indicator/NY.GDP.PCAP.CD)
   * 📈 **Inflation rate:** [data.worldbank.org/indicator/FP.CPI.TOTL.ZG](https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG)
   * 💼 **Unemployment rate:** [data.worldbank.org/indicator/SL.UEM.TOTL.ZS](https://data.worldbank.org/indicator/SL.UEM.TOTL.ZS)
   * 👥 **Total Population:** [data.worldbank.org/indicator/SP.POP.TOTL](https://data.worldbank.org/indicator/SP.POP.TOTL)
2. On the indicator page (top-right side), look for the **`DOWNLOAD`** box.
3. Click the **`CSV`** button. A zip file containing global historical time-series for all countries will immediately download!

##### Option B.2: Multi-Indicator Builder via World Development Indicators (WDI) DataBank
1. Open the World Bank WDI portal: 👉 **[https://databank.worldbank.org/source/world-development-indicators](https://databank.worldbank.org/source/world-development-indicators)**
2. In **Series**, search and check all 5 desired indicators:
   * ☑️ `GDP per capita (current US$)`
   * ☑️ `Inflation, consumer prices (annual %)`
   * ☑️ `Unemployment, total (% of total labor force)`
   * ☑️ `Population, total`
   * ☑️ `Population growth (annual %)`
3. In **Country**, click **Select all**.
4. In **Time**, click **Select all** (or select 1996–2023).
5. Click **Apply Changes** ➔ Click **Download options ▾** ➔ Select **CSV**.

> **📦 How to Extract Downloaded Files:**  
> When World Bank downloads a `.zip` file, right-click it ➔ select **"Extract All..."** ➔ inside you will find the main data CSV (e.g. `..._Data.csv` or `API_..._DS2_en_csv_v2_...csv`).

---

#### ⚡ Pro Tip: Can You Download All 6 Indicators in a Single Combined CSV?

**Yes!** If you prefer downloading everything at once in a single unified CSV file rather than downloading separate files, use any of these 3 methods:

##### 1. Two-File Download & Automatic PoliScope Merge (From Website)
> **⚠️ World Bank UI Constraint:** As you can see on the DataBank portal, the `Database` selector uses **radio buttons (🔘)** rather than checkboxes, meaning the World Bank site only allows selecting **one database at a time (`Selected 1`)**. 

To get all 6 indicators from the website:
1. **Download File 1 (WGI):** Select `Worldwide Governance Indicators` ➔ Select `Political Stability - Governance estimate` ➔ Download CSV.
2. **Download File 2 (WDI):** Select `World Development Indicators` ➔ Select `GDP per capita`, `Inflation`, `Unemployment`, and `Population` ➔ Download CSV.
3. **Drag Both Files Together into PoliScope:** Open **[http://127.0.0.1:8000/#data](http://127.0.0.1:8000/#data)** and drop **both CSV files simultaneously** into the upload area. PoliScope's engine will automatically join them on `Country Code + Year` into one unified multi-indicator dataset!

##### 2. 1-Click Full Dataset Export from PoliScope Web UI (Easiest)
1. Open PoliScope in your browser: **[http://127.0.0.1:8000/#data](http://127.0.0.1:8000/#data)** (Data Pipeline tab).
2. In the right panel under **Accepted formats**, click:  
   👉 **`Download Full Database CSV`**
3. Your browser will instantly download all 41 sovereign states across 28 longitudinal years with all 6 core indicators in one ready-to-use CSV (`all_countries_geopolitical_stability_1996_2024.csv`).

##### 3. Automated One-Command Live Harvester (CLI - Zero Clicking)
Run this single command in your terminal to harvest all 6 indicators for all countries directly from the World Bank REST API and automatically retrain the Scikit-Learn models:
```powershell
venv\Scripts\python manage.py fetch_worldbank_data --all
```

---

#### 🚀 C. How to Upload into PoliScope (Single or Multi-File)

1. **Launch PoliScope:** Ensure your local server is running (`python manage.py runserver`) and open **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)** in your browser.
2. **Navigate to Data Pipeline:** Click **Data Pipeline** in the sidebar (or press keyboard shortcut <kbd>7</kbd>, or go to `http://127.0.0.1:8000/#data`).
3. **Upload File(s):**
   * **Single File:** Drag and drop your downloaded WGI stability CSV into the dashed box **"Drop CSV files here"**.
   * **Multi-File Joining (WGI + Macro Series):** You can drag and drop **both** your WGI CSV and your WDI macroeconomic CSV into the upload box at the same time! PoliScope automatically joins multiple files together on `Country Code + Year`.
4. **Verify File Badge:** Confirm that your files show green badges (**`✓ Wide format`** or **`✓ In-file Country Col`**).
5. **Click "Run Pipeline":** Click the button **`▶ Run Pipeline`**.
6. **Watch Automated Pipeline:** The progress bar will advance through all 8 stages:
   * `Data` ➔ `Preprocessing` ➔ `EDA` ➔ `Feature Eng.` ➔ `Sync DB` ➔ `ML Training` ➔ `Evaluation` ➔ `Dashboard Live`
7. **Explore Live Insights:** Once complete, open **Country Explorer** (<kbd>2</kbd>), **Historical Trends** (<kbd>3</kbd>), or **Stress-Testing Predictions** (<kbd>4</kbd>) to analyze your data!

---

### ⚡ 3. Method 2: Fast-Track with Pre-Cleaned Dataset (`poliscope_full_dataset.csv`)

For instant testing with 100% indicator coverage across all 41 tracked sovereign nations, use the included clean dataset:
* **File location:** [`poliscope_full_dataset.csv`](poliscope_full_dataset.csv) in the repository root.
* **Specifications:** 41 countries · 24 longitudinal years (2000–2023) · WGI political stability + 5 macroeconomic drivers (994 observation rows).

**Execution:**
1. Navigate to **Data Pipeline** (`http://127.0.0.1:8000/#data`).
2. Drag and drop [`poliscope_full_dataset.csv`](poliscope_full_dataset.csv) into the upload area.
3. Click **`▶ Run Pipeline`**. All 8 stages will complete with 100% data coverage.

---

### 🤖 4. Method 3: Automated World Bank Live REST API Harvester (CLI)

Avoid manual browser downloads entirely. PoliScope includes an automated API harvesting command that interfaces directly with World Bank REST endpoints (`https://api.worldbank.org/v2/`):

```powershell
# Harvest official WGI + WDI series for a specific country (e.g. Nepal):
venv\Scripts\python manage.py fetch_worldbank_data --country=NPL

# Harvest and synchronize all 40+ sovereign entities + retrain ML models:
venv\Scripts\python manage.py fetch_worldbank_data --all

# Synchronize localized currency exchange rates and historical crisis milestones:
venv\Scripts\python manage.py fetch_worldbank_data --sync-currencies --seed-crises
```

---

### 🔄 5. Method 4: One-Click Reset to Demo Database

To restore the standard benchmark database at any time:
* **Via Web UI:** Open the **Data Pipeline** page and click the **"Reset to demo"** button.
* **Via Terminal:** Run:
  ```powershell
  venv\Scripts\python manage.py seed_demo_data
  ```

---

### 📋 Supported Data Formats & Tolerance Rules

PoliScope's data ingestion engine ([`data_cleaner.py`](core/services/data_cleaner.py) and [`page_data.js`](static/js/pages/page_data.js)) automatically recognizes two core table structures:

| Format Type | Recognized Headers & Columns | Description |
| :--- | :--- | :--- |
| **A) World Bank Wide** | `Country Name`, `Country Code`, `Series Name`, `Series Code`, `1996 [YR1996]`, `1997 [YR1997]` ... | Native format exported directly from the World Bank DataBank portal. |
| **B) Tidy Long** | `country_code`, `country_name`, `year`, `political_stability`, `gdp_per_capita`, `inflation`, `unemployment`, `population` | Canonical data science format. Missing values denoted by blanks, `..`, or `NA` are automatically interpolated. |

#### 🛡️ Graceful WGI Fallback Architecture
If your uploaded CSV contains **only Political Stability (WGI)** data without macroeconomic columns (GDP, inflation, unemployment):
* PoliScope does **not** crash or fail the pipeline.
* Missing macroeconomic drivers are automatically imputed with safe, neutral baseline values.
* The Political Stability longitudinal trajectory is saved to the SQLite database and rendered across the **Country Explorer**, **Historical Trends**, and **Global Spectrum** modules.

---

### 🛠️ Post-Ingestion Troubleshooting

* **Browser shows stale error message:** If your browser displayed a previous pipeline error, perform a hard reload using <kbd>Ctrl</kbd> + <kbd>F5</kbd> (or <kbd>Shift</kbd> + <kbd>F5</kbd>) to clear cached client scripts.
* **Single Country File:** If uploading data for a single country without country columns, choose the target country from the **Target Country** dropdown above the upload dropzone.
* **Custom Indicators:** To inspect raw data rows after upload, click the **"Download Full Database CSV"** button on the Data Pipeline page.

---

## 🧠 Model Methodology & Honest Evaluation

PoliScope prioritizes scientific honesty over black-box buzzwords:

- **The Stability Target:** We model the World Bank's Worldwide Governance Indicator (WGI) for *Political Stability and Absence of Violence*. Scores range from roughly **-2.5** (high fragility / unrest) to **+2.5** (institutional resilience).
- **Economic Features:** Inflation rate (`FP.CPI.TOTL.ZG`), total unemployment (`SL.UEM.TOTL.ZS`), GDP per capita (`NY.GDP.PCAP.CD`), and annual economic growth.
- **Strict Out-of-Sample Testing:** Models are trained strictly on data **before 2018** and evaluated on **2018–2023** test data. There is zero future-leakage.

### ⚠️ Important Limitations

- **Perception Indices:** WGI stability scores are composite indices compiled from expert surveys and business perceptions, not raw empirical counters.
- **Correlation ≠ Causation:** What-if simulation sliders demonstrate historical statistical associations, not guaranteed deterministic outcomes.
- **Black Swans:** Elections, military coups, and armed conflicts are fundamentally difficult to anticipate solely from macro figures.
- **Disclaimer:** PoliScope is built strictly for **educational and research analysis**, not for commercial investment decisions or state policymaking.

---

## 🔌 API for Developers

Need programmatic data for research, notebooks, or scripts? Everything is accessible via clean REST endpoints:

### List All Available Countries
```bash
curl http://127.0.0.1:8000/api/countries/
```

### Fetch Historical Macro Series for a Country
```bash
curl http://127.0.0.1:8000/api/series/NPL/
```

<details>
<summary><b>View Sample JSON Response</b></summary>

```json
{
  "country": {
    "code": "NPL",
    "name": "Nepal",
    "flag": "🇳🇵",
    "region": "Asia"
  },
  "series": [
    {
      "year": 2023,
      "political_stability": -0.85,
      "gdp_per_capita": 1336.0,
      "inflation": 7.8,
      "unemployment": 11.1
    }
  ]
}
```

</details>

### Run a Real-Time What-If Prediction
```bash
curl -X POST http://127.0.0.1:8000/api/predict/ \
  -H "Content-Type: application/json" \
  -d '{
    "code": "NPL",
    "year": 2025,
    "model": "Random Forest",
    "shocks": {
      "inflation": 4.5,
      "unemployment": 1.2,
      "gdp": -5.0
    }
  }'
```

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `code` | `string` | ISO 3166-1 alpha-3 code (e.g. `NPL`, `MYS`, `USA`, `IND`) |
| `year` | `integer` | Projection target year (2024–2026) |
| `model` | `string` | `"Random Forest"` or `"Linear Regression"` |
| `shocks` | `object` | Percentage point adjustments applied to baseline indicators |

---

## ⌨️ Keyboard Shortcuts

Speed through your research workflow without touching your mouse:

| Key | Action |
| :---: | :--- |
| <kbd>/</kbd> | Instant global country search dropdown |
| <kbd>,</kbd> | Settings modal (toggle Dark/Light theme, accent colors) |
| <kbd>1</kbd> – <kbd>7</kbd> | Jump directly to dashboard modules (Overview, Explorer, Predict, etc.) |
| <kbd>P</kbd> | Optimized print / export to PDF mode |
| <kbd>?</kbd> | View shortcut cheat sheet |
| <kbd>Esc</kbd> | Close active modal or search box |

---

## 🗂️ Project Architecture

```text
PoliScope/
├── build.sh                  # Render automated build script
├── render.yaml               # Render Infrastructure-as-Code Blueprint
├── manage.py                 # Django command-line runner
├── requirements.txt          # Python dependencies (Django, scikit-learn, WhiteNoise, Gunicorn)
├── data/                     # Clean sovereign datasets (WGI, WDI, Nepal case study, master CSV)
├── docs/assets/              # High-res screenshots, architecture SVG, demo GIF
├── core/                     # Core Django application
│   ├── services/             # ML predictor, training engine & data cleaner
│   ├── api_views.py          # JSON REST API endpoints
│   ├── views.py              # Single-page dashboard controller
│   ├── tests.py              # Automated test suite (24 unit & integration tests)
│   └── urls.py               # Route dispatcher
├── poliscope_config/         # Project settings and configuration
├── static/
│   ├── css/                  # Vanilla CSS design system (tokens, components, pages)
│   └── js/                   # Modular Chart.js controllers & state engine
└── templates/                # Modular Django HTML templates
```

---

## 🗺️ What's Next?

- [x] One-click production deployment on Render (`render.yaml` & `build.sh`)
- [x] High-performance static asset compression and caching via WhiteNoise
- [x] Automated test suite with 100% passing unit & integration tests (24 tests)
- [ ] Export high-resolution chart graphics (SVG/PNG) with 1 click
- [ ] Additional World Bank governance indicators (Rule of Law, Corruption Perception)

Have a feature request or an idea? Feel free to [open an issue](https://github.com/pycraft7/PoliScope/issues)!

---

## 🤝 Contributing

Contributions of any kind — from bug reports and documentation polish to new predictive models — are welcome!

1. Fork the project (`https://github.com/pycraft7/PoliScope/fork`)
2. Create your feature branch (`git checkout -b feature/awesome-addition`)
3. Commit your changes (`git commit -m 'feat: Add awesome addition'`)
4. Push to your branch (`git push origin feature/awesome-addition`)
5. Open a Pull Request

---

## 📚 Citations & Data Sources

- **World Bank Group**: [Worldwide Governance Indicators (WGI)](https://www.worldbank.org/en/publication/worldwide-governance-indicators) & [World Development Indicators (WDI)](https://datatopics.worldbank.org/world-development-indicators/)
- **Core Open Source Stack**: [Django](https://www.djangoproject.com/), [scikit-learn](https://scikit-learn.org/), [Chart.js](https://www.chartjs.org/)

If you use PoliScope in your academic work, journalism, or research, please cite:

```bibtex
@software{poliscope2026,
  author    = {pycraft7},
  title     = {PoliScope: Macroeconomic Geopolitical Risk Intelligence and Prediction},
  url       = {https://github.com/pycraft7/PoliScope},
  year      = {2026}
}
```

---

## 📄 License

PoliScope is open-source software licensed under the **[MIT License](LICENSE)**.

<p align="center">
  <b>⭐ If you find PoliScope useful or intriguing, please give it a star on GitHub! It helps more researchers discover it.</b><br/>
  <sub>Crafted with passion for researchers, students, and curious analysts worldwide.</sub>
</p>
