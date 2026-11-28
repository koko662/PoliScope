# PoliScope — Development Roadmap & Task Tracker (`Task.md`)

## 1. Project Status Overview

| Phase | Description | Status | Completion Date |
| :--- | :--- | :--- | :--- |
| **Phase 1** | Frontend Architecture & Complete Interactive UI | **Completed** | Oct 2026 |
| **Phase 2** | Project Documentation & Engineering Governance | **Completed** | Oct 2026 |
| **Phase 3** | Python Django Backend (MVT) & Real ML Model Training | **Upcoming** | Q4 2026 |
| **Phase 4** | Real-Time Conflict Event Feeds & Automated Pipeline | **Planned** | Q1 2027 |

---

## 2. Completed Milestones (Phase 1 & Phase 2)

- [x] **Global Overview Page (`#p-global`)**:
  - [x] Executive macro stats (average score, risk distribution counts).
  - [x] Interactive stability donut chart with filter linking.
  - [x] Continuous stability dot-plot scale with collision detection.
  - [x] Global longitudinal trendline since 1996 with middle-half IQR band.
  - [x] Movers and extremes tables with custom SVG sparklines.
  - [x] Early-warning alert triggers for sudden drops and inflation surges.
  - [x] Searchable, sortable country directory with Table/Card layout toggles.
- [x] **Country Explorer (`#p-explorer`)**:
  - [x] Dynamic hero card with flag, ISO code, and multi-year range slider (1996–2023).
  - [x] Automated NLP-style executive briefing generator.
  - [x] 4 KPI cards with micro-sparklines and YoY delta computations.
  - [x] Multi-metric line chart with indexed base-100 mode and historical crisis event shading.
  - [x] 5-axis percentile radar chart comparing nation vs. peer median.
  - [x] 10-year country-year data table with CSV export.
- [x] **Trends & Analysis (`#p-trends`)**:
  - [x] Multi-country time-series comparison overlay.
  - [x] $5\times 5$ Pearson correlation matrix with heat gradient.
  - [x] Scatter plot with dynamic Ordinary Least Squares (OLS) trendline.
  - [x] Country $\times$ Year stability heatmap matrix.
- [x] **Prediction Engine (`#p-predict`)**:
  - [x] Target horizon year selection (1–3 years ahead) and model selector.
  - [x] Real-time what-if scenario simulator with sliders for Inflation, Unemployment, and GDP.
  - [x] Preset shock buttons (*Recession*, *Inflation Shock*, *Strong Growth*, *Neutral*).
  - [x] Needle gauge with animated count-up score display.
  - [x] Feature importance breakdown and factor driver direction indicators.
  - [x] 15-year history + 3-year projection chart with RMSE confidence interval bands.
  - [x] Pinned scenario store with side-by-side comparison and CSV export.
- [x] **Compare Countries (`#p-compare`)**:
  - [x] Synchronized 4-country side-by-side dashboard.
  - [x] Comparative radar profiles and color-coded table matrix highlighting top values.
- [x] **Model Evaluation (`#p-eval`)**:
  - [x] Out-of-sample benchmark metrics (MAE, RMSE, $R^2$).
  - [x] Predicted vs. Actual scatter plot with 45-degree parity line.
  - [x] Residual error distribution histogram and temporal RMSE tracking.
- [x] **Data Pipeline (`#p-data`)**:
  - [x] Client-side drag-and-drop CSV uploader supporting World Bank Wide and Tidy Long schemas.
  - [x] Missing value imputation with linear interpolation and outlier detection.
  - [x] 8-stage interactive pipeline progress stepper with live console log.
  - [x] Full demo data reset functionality.
- [x] **Platform Polish & UX Features**:
  - [x] Geolocation detection with fallback to browser language/timezone.
  - [x] Display settings drawer (Dark/Light/System theme, 5 accent palettes, Cozy/Compact density).
  - [x] Keyboard shortcuts (`Ctrl+K`, `1–8`, `T`, `,`, `/`, `Esc`).
  - [x] Fullscreen chart modal mode.
  - [x] Deep linking hash routing (`#page/country/from-to`).
  - [x] Chart PNG snapshot export and clipboard copying.
- [x] **Repository Documentation Suite**:
  - [x] `architecture.md` (System components, data lifecycles, and backend roadmap).
  - [x] `design.md` (Design system, tokens, typography, and responsive breakpoints).
  - [x] `memory.md` (Project state registry, storage schemas, and mathematical algorithms).
  - [x] `prd.md` (Product requirements, personas, and functional specs).
  - [x] `Rule.md` (Engineering rules, coding standards, and accessibility mandates).
  - [x] `Task.md` (Project roadmap, milestone tracking, and upcoming backlog).

---

## 3. Upcoming Backlog & Engineering Roadmap

### Phase 3: Backend Infrastructure & Machine Learning Services (High Priority)
- [ ] **Task 3.1: Python Django Application Setup**:
  - Initialize standard Django project structure (`manage.py`, `poliscope_project/`, `core/`).
  - Configure Django settings, templates directory (`templates/`), and static files (`static/`).
  - Define Django ORM models (`Country`, `CountryYearData`, `ScenarioPin`) with migration scripts.
- [ ] **Task 3.2: Real Machine Learning Pipeline**:
  - Build model training script using `scikit-learn` and `xgboost`.
  - Implement time-based walk-forward cross-validation (training: 1996–2017, testing: 2018–2023).
  - Export trained models to `.joblib` / ONNX runtime artifacts.
- [ ] **Task 3.3: Database Persistence**:
  - Create PostgreSQL / TimescaleDB schema for storing country observations and precomputed predictions.
  - Implement Alembic database migration scripts.
- [ ] **Task 3.4: Frontend API Integration**:
  - Update `API` methods in [`Poliscope_dashboard.html`](file:///c:/Users/sande/OneDrive/Desktop/PoliScope/Poliscope_dashboard.html) to conditionally use `fetch('/api/v1/...')` when backend is online.

### Phase 4: Data Integration & Advanced Intelligence (Medium Priority)
- [ ] **Task 4.1: Automated World Bank API Harvester**:
  - Build scheduled cron job fetching latest WGI and WDI indicator releases annually.
- [ ] **Task 4.2: Event & Conflict Integration**:
  - Ingest ACLED / GDELT event stream data (protests, riots, state violence) as leading indicator features.
- [ ] **Task 4.3: Automated Executive PDF Dossier Generator**:
  - Generate formatted multi-page PDF country risk briefs with headless browser rendering.
- [ ] **Task 4.4: Multi-Language Localization (i18n)**:
  - Add translation dictionaries for multilingual UI support (English, Nepali, Spanish, French).

---

## 4. Immediate Next Actions

1. Review and verify all generated markdown documentation files:
   - [`architecture.md`](file:///c:/Users/sande/OneDrive/Desktop/PoliScope/architecture.md)
   - [`design.md`](file:///c:/Users/sande/OneDrive/Desktop/PoliScope/design.md)
   - [`memory.md`](file:///c:/Users/sande/OneDrive/Desktop/PoliScope/memory.md)
   - [`prd.md`](file:///c:/Users/sande/OneDrive/Desktop/PoliScope/prd.md)
   - [`Rule.md`](file:///c:/Users/sande/OneDrive/Desktop/PoliScope/Rule.md)
   - [`Task.md`](file:///c:/Users/sande/OneDrive/Desktop/PoliScope/Task.md)
2. Commit documentation files to git repository with a clean human commit message.
