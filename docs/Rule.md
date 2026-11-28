# PoliScope — Engineering Guidelines & Architectural Rules (`Rule.md`)

## 1. Core Engineering Principles

### Rule 1.1: Dependency Minimalism
- **Zero Heavy Frameworks**: Do not introduce React, Vue, Angular, or jQuery into this application unless a formal architectural migration is initiated.
- **Vanilla Modern Standards**: Use modern Vanilla JavaScript (ES2022+), standard DOM APIs (`querySelector`, `addEventListener`, `MutationObserver`, `ResizeObserver`), and Vanilla CSS custom properties.
- **Single External Library**: `Chart.js` (loaded via CDN) is the sole permitted client-side visualization runtime. Do not add D3, Lodash, or Moment.js.

### Rule 1.2: Single Source of Truth for Data (`API` Layer)
- Every UI component or page controller must read and request data through the unified `API` abstraction object (`API.countries()`, `API.series(code)`, `API.predict(...)`, `API.evalData()`).
- Never allow UI components to mutate the raw `DB` object directly. All mutations must occur through the data pipeline ingestion module (`apply()`).

---

## 2. Code Quality & Formatting Rules

### Rule 2.1: JavaScript Conventions
1. **Clean Selectors**: Use helper wrappers `$(selector)` for single elements and `$$(selector)` for element arrays.
2. **Chart Lifecycle Discipline**:
   - Always verify if an existing Chart instance exists in the registry `CH[canvasId]` and call `destroy()` before initializing a new instance.
   - Failure to destroy prior charts causes severe memory leaks and canvas flickering.
   ```javascript
   // Mandatory Pattern
   function renderChart(id, config) {
     if (CH[id]) {
       CH[id].destroy();
     }
     CH[id] = new Chart($(id), config);
   }
   ```
3. **Event Delegation**:
   - Prefer event delegation on parent containers (`document.addEventListener('click', ...)` with `e.target.closest('[data-action]')`) rather than binding listeners to dozens of dynamically rendered child nodes.
4. **Safe Numeric Handling**:
   - Always sanitize string numbers using the helper `num(val)` which strips commas, trims whitespace, and detects missing values (`..`, `null`, `nan`, `n/a`).

---

## 3. CSS & Design System Rules

### Rule 3.1: Tokenized Styling via CSS Variables
- Hardcoded hex codes (`#111827`, `#ef4444`) are strictly forbidden inside component selectors. Always reference semantic CSS variables:
  ```css
  /* Good */
  color: var(--tx);
  background: var(--card);
  border-color: var(--bd);

  /* Prohibited */
  color: #111827;
  background: #ffffff;
  border-color: #e5e7eb;
  ```
- Use `color-mix()` for translucent tints and borders to ensure automated color adaptation across custom accent themes.

### Rule 3.2: Spatial Rhythm & Typography
- Adhere to the $4\text{px} / 8\text{px}$ spatial grid rhythm for margins, padding, and gaps.
- Numeric displays must include `font-variant-numeric: tabular-nums` to prevent layout jittering during count-up transitions or live data updates.
- Display headers must use `var(--fd)` (`Jura`); body text must use `var(--fb)` (`Exo`).

### Rule 3.3: Mobile First & Responsive Disciplines
- Never use fixed pixel widths on container elements. Use fluid declarations: `width: min(320px, 45vw)` or `max-width: 1280px; margin: auto`.
- Always verify behavior on mobile breakpoints ($\le 900\text{px}$ and $\le 600\text{px}$). Ensure the mobile dock does not overlap page content (`padding-bottom: calc(108px + env(safe-area-inset-bottom, 0px))`).

---

## 4. Accessibility & UX Mandates

1. **Keyboard Accessibility**:
   - All interactive controls (`button`, `a`, `input`, `select`) must possess visible, high-contrast focus rings (`:focus-visible`).
   - Global shortcuts (`Ctrl+K`, `1–8`, `T`, `,`, `/`, `Esc`) must not intercept input when focused on native text inputs or textareas.
2. **Accessible Labels**:
   - Every icon-only button must include descriptive `aria-label` and `title` attributes.
   - Dynamic status messages and live data counters must use `aria-live="polite"`.
3. **Reduced Motion**:
   - Honor the user's operating system preferences via `@media (prefers-reduced-motion: reduce)` by disabling smooth scrolls, count-up animations, and Chart.js animation durations.

---

## 5. Version Control & Commit Standards

- **Human-style, readable commits**: Keep messages concise, natural, and descriptive (e.g., `add poliscope dashboard`, `enhance mobile navigation dock`, `update scenario prediction formulas`).
- Avoid robotic or auto-generated commit spam.
- Always verify repository integrity with `git status` before and after major documentation or code changes.

---

## 6. Human-Style Docstrings & Code Comments (English)

### Rule 6.1: Write Comments Like a Real Human Engineer
- **Explain the "Why", not the "What"**: Do not restate what the code already says. Explain the business intent, assumption, or edge-case reason.
- **Keep it crisp and conversational**: Avoid essay-length, robotic AI-generated docstrings. A clean 1–2 line summary is preferred.

```python
# ❌ ROBOTIC / AI-GENERATED (DO NOT WRITE THIS):
"""
This is the predict_stability function.
Parameters:
    latest_record (CountryYearData): An instance of CountryYearData representing the latest record.
    target_year (int): An integer representing the target year for the prediction.
    model_name (str): The name of the machine learning model to be used.
Returns:
    float: A floating point value representing the computed predicted stability score.
"""

# ✅ HUMAN / CLEAN & DIRECT (WRITE THIS):
def predict_stability(latest_record, target_year, model_name='Random Forest', shock_offsets=None):
    """
    Predict next year's stability score based on latest data and user shock scenarios.
    Returns clamped score [-2.5, +2.5].
    """
```

### Rule 6.2: Human Inline Comments Examples
```python
# Good: Explains domain nuance
# World Bank wide files use '..' or blanks to denote missing values
if val in ('', '..', 'NA', 'n/a'):
    return None

# Good: Explains tricky math / edge case
# Clamp to valid WGI scale bounds so charts don't render off-screen
return max(-2.5, min(2.5, round(score, 2)))

# Prohibited: Restating the syntax
# loop over all items in countries list
for country in countries:
```

### Rule 6.3: No Decorative ASCII Borders or Fancy Dividers
- **Strictly Prohibited**: Do NOT use decorative banners or filler symbols like `/* ============================== */`, `/* ---------- Section ---------- */`, or `# -----------------------`.
- **Standard Clean Comments Only**: Use simple, natural, standard single-line or multi-line comments native to each language:
  - **CSS**: `/* Sidebar navigation */`
  - **JavaScript**: `// Country search handler`
  - **Python**: `# Filter out regional aggregates`
  - **HTML**: `<!-- Header search bar -->`


---

## 7. Standard Django Project Structure

Every developer and AI agent must adhere to this exact directory layout:

```
PoliScope/
│
├── manage.py                          # Standard Django command-line utility
├── requirements.txt                   # Minimal pinned Python dependencies
├── .gitignore                         # Python/Django standard gitignore
│
├── poliscope_project/                 # Main Django project package
│   ├── __init__.py
│   ├── settings.py                    # App settings, DB config, Static/Template paths
│   ├── urls.py                        # Root URL configuration
│   ├── wsgi.py                        # WSGI server gateway
│   └── asgi.py                        # ASGI server gateway
│
├── core/                              # Core application (Analytics & Dashboard)
│   ├── __init__.py
│   ├── apps.py                        # App configuration
│   ├── models.py                      # Country & CountryYearData database models
│   ├── views.py                       # Template views (DashboardView)
│   ├── api_views.py                   # Clean JSON endpoints (predict, series, upload)
│   ├── urls.py                        # App routing
│   │
│   ├── services/                      # Pure Python business & ML logic
│   │   ├── __init__.py
│   │   ├── ml_predictor.py            # Prediction math & scikit-learn models
│   │   └── data_cleaner.py            # CSV parsing, interpolation & outlier checks
│   │
│   └── management/commands/           # Custom CLI commands
│       └── seed_demo_data.py          # Seeds initial 40+ countries into DB
│
├── templates/                         # Django HTML Templates
│   ├── base.html                      # Root HTML document shell, CDN scripts, fonts
│   ├── includes/
│   │   ├── header.html                # Search bar, country switcher, settings trigger
│   │   ├── sidebar.html               # Navigation menu (desktop rail / mobile dock)
│   │   └── settings_modal.html        # Display theme & accent drawer
│   ├── dashboard/
│   │   ├── index.html                 # Main dashboard single-page container
│   │   ├── page_global.html           # Global overview module
│   │   ├── page_explorer.html         # Country explorer module
│   │   ├── page_trends.html           # Trends & correlation heatmap module
│   │   ├── page_predict.html          # Prediction & what-if simulator module
│   │   ├── page_compare.html          # Multi-country compare module
│   │   ├── page_eval.html             # Model evaluation module
│   │   └── page_data.html             # Data pipeline & upload module
│   ├── errors/
│   │   ├── 403.html                   # 403 Forbidden page
│   │   ├── 404.html                   # 404 Not Found page
│   │   └── 500.html                   # 500 Server Error page
│   └── auth/
│       ├── login.html                 # Analyst login page
│       └── register.html              # Analyst registration page
│
├── static/                            # Modular Static Assets
│   ├── css/
│   │   ├── tokens.css                 # Colors, themes, dark/light variables
│   │   ├── layout.css                 # Responsive grid, sidebar, header
│   │   ├── components.css             # Cards, buttons, tables, gauge, dot scale
│   │   └── pages/                     # Page-specific modular stylesheets
│   │       ├── page_global.css        # Global overview styles (KPIs, dot plots)
│   │       ├── page_explorer.css      # Country deep-dive styles
│   │       ├── page_trends.css        # Trends & correlation heatmap styles
│   │       ├── page_predict.css       # What-if policy simulator sliders & gauge
│   │       ├── page_compare.css       # Multi-country comparison tables & tags
│   │       ├── page_eval.css          # Model evaluation & accuracy metrics styles
│   │       ├── page_data.css          # Data upload dropzone & data table styles
│   │       ├── page_error.css         # Error pages (404, 500, 403) styling
│   │       └── page_auth.css          # Authentication (login/register) styling
│   └── js/
│       ├── api.js                     # Fetch client talking to Django backend
│       ├── state.js                   # Reactive dashboard state & helpers
│       ├── charts.js                  # Chart.js configs & custom plugins
│       ├── main.js                    # Router, UI events, keyboard shortcuts
│       └── pages/                     # Page-specific modular controllers
│           ├── page_global.js         # Global overview charts & logic
│           ├── page_explorer.js       # Explorer indicators & country breakdown
│           ├── page_trends.js         # Trends time-series & correlation matrix
│           ├── page_predict.js        # Policy simulation engine & gauge
│           ├── page_compare.js        # Cross-country line sync & comparison
│           ├── page_eval.js           # Feature importance & regression charts
│           ├── page_data.js           # CSV drag-and-drop parsing & export
│           └── page_auth.js           # Auth form client-side validation
│
└── docs/                              # Project Documentation
    ├── architecture.md
    ├── design.md
    ├── memory.md
    ├── prd.md
    ├── Rule.md
    ├── Task.md
    └── backend_frontend_logic.md
```

