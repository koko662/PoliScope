# PoliScope — Project Memory & Technical Context

## 1. Project Background & Context

**PoliScope** was developed to bridge the gap between academic political science datasets (World Bank Worldwide Governance Indicators, World Development Indicators, conflict databases) and interactive, actionable geopolitical intelligence dashboards.

Existing institutional tools are often static PDF reports or clunky database query builders. PoliScope delivers an intuitive, instant-feedback interface enabling analysts, policymakers, researchers, and journalists to track trajectories, compare peers, run what-if stress tests, and inspect model logic in real time.

---

## 2. Key Technical Decisions & Rationale

| Decision | Choice | Rationale |
| :--- | :--- | :--- |
| **Zero-Build Architecture** | Single-file HTML/CSS/JS with CDN Chart.js | Zero setup barrier, instantly runnable on any browser, inspectable, and easily embeddable or portable. |
| **API Abstraction Layer** | Central `API` object pattern | Decouples UI presentation from data fetching; replacing mock functions with `fetch()` calls transitions client to production backend without changing markup. |
| **Deterministic Seed PRNG** | Mulberry32 (`mb()`) | Ensures identical historical time-series generation across sessions while keeping file size small (~160 KB). |
| **Custom Visual Components** | Hand-rolled Canvas/SVG widgets | Precision over bloat: custom scale dot collision algorithm, sparklines, radar charts, and custom Chart.js crosshairs without heavy auxiliary libraries. |
| **Storage Architecture** | Synchronous `localStorage` with JSON serialization | Persists user preferences, custom watchlists, and pinned scenarios offline with immediate hydration. |

---

## 3. Global State Registry

The application runtime state is coordinated via concise, top-level state variables:

### 3.1 Session & Navigation State
```javascript
S = {
  c: 'MYS',        // Currently selected ISO-3 country code (e.g. 'NPL', 'MYS', 'USA')
  from: 1996,      // Selected start year for temporal queries
  to: 2023,        // Selected end year
  tab: 'stab',     // Selected metric in Explorer view ('stab', 'gdp', 'inf', 'unemp', 'pop', 'all')
  pred: false      // Boolean flag indicating if prediction has been executed
}
```

### 3.2 Configuration Constants (`CFG`)
```javascript
CFG = {
  high: -0.75,     // Threshold below which a country is classified "High Risk"
  low: 0.25,       // Threshold at or above which a country is classified "Low Risk"
  y0: 1996,        // Minimum supported historical dataset year
  y1: 2023         // Maximum supported historical dataset year
}
```

### 3.3 Core In-Memory Stores
- `DB[countryCode]`: Dictionary mapping ISO-3 code to an array of annual observation records.
- `LIST`: Array of `{ code, name, flag }` objects representing all registered nations.
- `EV`: Model evaluation benchmarks cache (`{ 'Linear Regression': { mae, rmse, r2, pts }, 'Random Forest': ... }`).
- `BEST`: String identifier of the top-performing model based on minimal RMSE (defaults to `'Random Forest'`).
- `IND`: Indicator registry containing metric labels, brand colors, and number formatters.
- `WL`: Active watchlist country codes array (persisted to `localStorage['ps-wl']`).
- `PINS`: Scenario simulation comparison snapshots (persisted to `localStorage['ps-pins']`).
- `U`: Display & theme preferences (`mode`, `acc`, `dens`, `tips`).
- `GF`: Global overview directory filters (`r` risk filter, `g` region, `q` query string, `o` sort, `v` view mode).

---

## 4. LocalStorage Contracts

| Key | Type | Description | Fallback Default |
| :--- | :--- | :--- | :--- |
| `ps-mini` | `string` (`"1"` \| `"0"`) | Sidebar collapse state on desktop | `"0"` (expanded) |
| `ps-wl` | `JSON string` (`string[]`) | Array of starred country ISO codes | `[]` |
| `ps-ui` | `JSON string` (`object`) | `{ mode, acc, dens, tips }` user UI preferences | `{ mode: 'system', acc: 'plum', dens: 'cozy', tips: true }` |
| `ps-pins` | `JSON string` (`object[]`) | Array of saved scenario simulation snapshots | `[]` |
| `ps-seen` | `string` (`"1"`) | Onboarding modal dismissal flag | None (shows on first visit) |

---

## 5. Mathematical Algorithms Implemented

### 5.1 Deterministic PRNG: Mulberry32
```javascript
const mb = a => () => {
  a |= 0; a = a + 0x6D2B79F5 | 0;
  let t = Math.imul(a ^ a >>> 15, 1 | a);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
  return ((t ^ t >>> 14) >>> 0) / 4294967296;
};
```
Used to procedurally generate historical data, evaluate residuals, and ensure consistent results across reloads without network latency.

### 5.2 Pearson Correlation Coefficient ($r$)
```javascript
const pearson = (a, b) => {
  const n = a.length, ma = a.reduce((x, y) => x + y) / n, mb = b.reduce((x, y) => x + y) / n;
  let s = 0, va = 0, vb = 0;
  a.forEach((x, i) => {
    s += (x - ma) * (b[i] - mb);
    va += (x - ma) ** 2;
    vb += (b[i] - mb) ** 2;
  });
  return s / Math.sqrt(va * vb) || 0;
};
```
Powering the $5\times 5$ correlation heatmap and automated executive summary relationship detection.

### 5.3 Ordinary Least Squares (OLS) Linear Regression Line
```javascript
const ols = (x, y) => {
  const n = x.length, mx = x.reduce((a, b) => a + b) / n, my = y.reduce((a, b) => a + b) / n;
  let s = 0, v = 0;
  x.forEach((a, i) => { s += (a - mx) * (y[i] - my); v += (a - mx) ** 2; });
  const m = s / v || 0;
  return [m, my - m * mx];
};
```
Computes trend slope $m$ and intercept $b$ for dynamic scatter plots.

### 5.4 Temporal Missing Value Linear Interpolation (`fill`)
Fills gaps between non-null values with linear interpolation and boundary clamping to sanitize uploaded World Bank CSV files.

---

## 6. Known Constraints & Technical Debt

1. **Client-side ML Simulation**:
   - *Current State*: The current Random Forest predictions use calibrated algebraic non-linear response approximations.
   - *Next Step*: Connect to Django backend running trained `scikit-learn` / `xgboost` `.joblib` models via `core/services/ml_predictor.py`.
2. **Memory Footprint with Large Uploads**:
   - The CSV parser operates in memory. Ingesting files $>50\text{MB}$ directly in the browser may cause UI stuttering on low-spec client devices.
3. **Chart.js Canvas Resize Loop**:
   - Window resize events are debounced with `requestAnimationFrame` and `setTimeout` (150ms) to prevent `ResizeObserver loop limit exceeded` warnings.
