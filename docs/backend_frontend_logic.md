# PoliScope — Full-Stack Django & Frontend Logic Specification (`backend_frontend_logic.md`)

> **Strict Enforcement for AI Assistants:**  
> Any AI agent or developer implementing features in this repository must strictly adhere to the guidelines, conventions, and structures documented below. Do not introduce arbitrary architectures, external JavaScript frameworks (such as React, Vue, or Next.js), Node.js build tooling, or unnecessary microservices. The entire backend must remain native **Python Django** paired with **Django Templates** and **Vanilla JS**.

---

## 1. System Architecture Philosophy

1. **Idiomatic Django (MVT Pattern):** Adhere to the standard Django Model-View-Template architecture without adding bloated abstraction layers.
2. **Hybrid Modern Frontend:** Django Templates render the initial HTML skeleton, metadata, and seed JSON; in-browser Vanilla JavaScript and Chart.js drive real-time data visualisations, interactive filters, and dashboard reactivity.
3. **Zero Frontend Bloat:** Do not add Node.js, Webpack, Vite, or npm dependencies. All static files must be served natively via Django's `staticfiles` system.

---

## 2. Standard Directory Layout

```
PoliScope/
│
├── manage.py                          # Standard Django command-line execution script
├── requirements.txt                   # Pinned Python dependencies (django, pandas, scikit-learn, etc.)
├── .env.example                       # Template for local environment variables
├── .gitignore                         # Python, Django, and SQLite gitignore
│
├── poliscope_project/                 # Root Django configuration package
│   ├── __init__.py
│   ├── settings.py                    # Project settings, database config, static/templates paths
│   ├── urls.py                        # Root URL router
│   ├── wsgi.py                        # WSGI production server gateway
│   └── asgi.py                        # ASGI asynchronous gateway
│
├── core/                              # Core analytics & dashboard application
│   ├── __init__.py
│   ├── admin.py                       # Django admin configuration for models
│   ├── apps.py                        # Application registry configuration
│   ├── models.py                      # Database schema (Country, CountryYearData, ScenarioPin)
│   ├── forms.py                       # CSV upload and input validation forms
│   ├── views.py                       # Template rendering views (DashboardView)
│   ├── api_views.py                   # Lightweight JSON API endpoints (JsonResponse)
│   ├── urls.py                        # App-level routing
│   │
│   ├── services/                      # Pure Python business and ML services
│   │   ├── __init__.py
│   │   ├── ml_predictor.py            # Model inference, what-if sensitivity logic
│   │   ├── data_cleaner.py            # CSV sniffing, deduplication, interpolation
│   │   └── statistics.py              # Pearson correlation and OLS trendline math
│   │
│   └── management/commands/           # Custom Django management commands
│       └── seed_demo_data.py          # Command to populate initial 40+ countries: `manage.py seed_demo_data`
│
├── templates/                         # Django HTML Templates
│   ├── base.html                      # Root HTML shell, fonts, and Chart.js CDN scripts
│   ├── includes/
│   │   ├── header.html                # Search input, country switcher, settings trigger
│   │   ├── sidebar.html               # Desktop navigation rail / mobile dock bar
│   │   └── settings_modal.html        # Theme, accent, and density settings drawer
│   └── dashboard/
│       ├── index.html                 # Main dashboard single-page container
│       ├── page_global.html           # Global overview module
│       ├── page_explorer.html         # Country explorer module
│       ├── page_trends.html           # Indicator trends & correlation heatmap module
│       ├── page_predict.html          # ML prediction engine & what-if simulator module
│       ├── page_compare.html          # Multi-country comparative dashboard module
│       ├── page_eval.html             # Model evaluation and benchmarks module
│       └── page_data.html             # Automated data pipeline & uploader module
│
├── static/                            # Static Assets (Django collectstatic compliant)
│   ├── css/
│   │   ├── tokens.css                 # Color palettes, dark/light CSS variables
│   │   ├── layout.css                 # Responsive grid, sidebar, header, mobile dock styles
│   │   └── components.css             # Cards, buttons, gauges, dot-scale, tables
│   └── js/
│       ├── api.js                     # Client-side API adapter querying Django endpoints
│       ├── state.js                   # Reactive state store (S, CFG, IND)
│       ├── charts.js                  # Chart.js configs and custom canvas plugins
│       └── main.js                    # Route listeners, keyboard shortcuts, DOM bindings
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

---

## 3. Database Models Specification (`core/models.py`)

All models must include clean, human-style docstrings and clear fields.

### 3.1 Country Model
```python
from django.db import models

class Country(models.Model):
    """
    Stores registered sovereign nations and their geographical metadata.
    """
    REGION_CHOICES = [
        ('Asia', 'Asia'),
        ('Europe', 'Europe'),
        ('Americas', 'Americas'),
        ('Middle East', 'Middle East'),
        ('Africa', 'Africa'),
        ('Oceania', 'Oceania'),
        ('Other', 'Other'),
    ]

    code = models.CharField(max_length=3, primary_key=True, help_text="ISO-3 Country Code (e.g., NPL, USA)")
    name = models.CharField(max_length=100)
    flag = models.CharField(max_length=10, help_text="Unicode flag emoji (e.g., 🇳🇵)")
    region = models.CharField(max_length=30, choices=REGION_CHOICES, default='Other')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Countries'

    def __str__(self):
        return f"{self.flag} {self.name} ({self.code})"
```

### 3.2 CountryYearData Model
```python
class CountryYearData(models.Model):
    """
    Annual macroeconomic and governance observations for a specific country.
    """
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='series')
    year = models.IntegerField(db_index=True)
    political_stability = models.FloatField(help_text="WGI Stability Score [-2.5 to +2.5]")
    gdp_per_capita = models.FloatField(help_text="GDP per capita in current USD")
    inflation = models.FloatField(help_text="Annual Inflation rate % (CPI)")
    unemployment = models.FloatField(help_text="Unemployment rate %")
    population = models.FloatField(help_text="Total population in Millions")
    population_growth = models.FloatField(default=0.0, help_text="YoY population growth %")

    class Meta:
        unique_together = ('country', 'year')
        ordering = ['country', 'year']
        indexes = [
            models.Index(fields=['country', 'year']),
        ]

    def __str__(self):
        return f"{self.country.code} ({self.year}): Stability={self.political_stability}"
```

### 3.3 ScenarioPin Model
```python
class ScenarioPin(models.Model):
    """
    User-pinned scenario simulation runs for comparative tracking.
    """
    session_key = models.CharField(max_length=40, db_index=True, blank=True)
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    target_year = models.IntegerField()
    model_name = models.CharField(max_length=50)
    scenario_desc = models.CharField(max_length=200)
    predicted_score = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
```

---

## 4. Backend Routing & Views Logic

Use lightweight native `JsonResponse` endpoints rather than pulling in the heavyweight Django REST Framework (DRF).

### 4.1 URL Routing (`core/urls.py`)
```python
from django.urls import path
from . import views, api_views

urlpatterns = [
    # Main template rendering view
    path('', views.DashboardView.as_view(), name='dashboard'),
    
    # Lightweight JSON endpoints consumed by static/js/api.js
    path('api/countries/', api_views.country_list_api, name='api_countries'),
    path('api/series/<str:code>/', api_views.country_series_api, name='api_country_series'),
    path('api/predict/', api_views.predict_api, name='api_predict'),
    path('api/upload-csv/', api_views.upload_csv_api, name='api_upload_csv'),
    path('api/eval-data/', api_views.evaluation_data_api, name='api_eval_data'),
]
```

### 4.2 Template View (`core/views.py`)
```python
import json
from django.views.generic import TemplateView
from django.core.serializers.json import DjangoJSONEncoder
from .models import Country

class DashboardView(TemplateView):
    """
    Renders the unified PoliScope dashboard template with initial seed context
    to ensure zero-latency first-page render.
    """
    template_name = 'dashboard/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Prefetch countries so frontend doesn't need a second network request on boot
        countries_qs = Country.objects.prefetch_related('series').all()
        countries_data = [
            {'code': c.code, 'name': c.name, 'flag': c.flag, 'region': c.region}
            for c in countries_qs
        ]
        context['countries_json'] = json.dumps(countries_data, cls=DjangoJSONEncoder)
        return context
```

### 4.3 Clean JSON API View (`core/api_views.py`)
```python
import json
from django.http import JsonResponse
from django.views.decorators.http import require_GET, require_POST
from .models import Country, CountryYearData
from .services.ml_predictor import predict_stability

@require_GET
def country_series_api(request, code):
    """
    Return full time-series records for a requested country code.
    """
    country = Country.objects.filter(code=code.upper()).first()
    if not country:
        return JsonResponse({'error': 'Country not found'}, status=404)

    series = list(country.series.values(
        'year', 'political_stability', 'gdp_per_capita',
        'inflation', 'unemployment', 'population', 'population_growth'
    ))
    return JsonResponse({'code': country.code, 'name': country.name, 'series': series})

@require_POST
def predict_api(request):
    """
    Run what-if scenario prediction on the latest country record.
    """
    try:
        payload = json.loads(request.body)
        code = payload.get('code')
        year = int(payload.get('year', 2024))
        model_name = payload.get('model', 'Random Forest')
        offsets = payload.get('offsets', {})
    except (ValueError, KeyError):
        return JsonResponse({'error': 'Invalid request payload'}, status=400)

    latest = CountryYearData.objects.filter(country__code=code).order_by('-year').first()
    if not latest:
        return JsonResponse({'error': 'No historical data found for country'}, status=404)

    score = predict_stability(latest, target_year=year, model_name=model_name, shock_offsets=offsets)
    
    return JsonResponse({
        'code': code,
        'year': year,
        'predicted_score': score,
        'risk_label': 'High Risk' if score < -0.75 else ('Low Risk' if score >= 0.25 else 'Moderate Risk')
    })
```

### 4.4 ML Service Logic (`core/services/ml_predictor.py`)
```python
import math

def sensitivity_function(inflation, unemployment, gdp_per_capita):
    """
    Calculate the non-linear macroeconomic sensitivity factor:
    g(i, u, gdp) = -0.012*(i - 4) - 0.008*(u - 6) + 0.12*log10(gdp / 10000)
    """
    gdp_safe = max(gdp_per_capita, 100.0)
    return -0.012 * (inflation - 4.0) - 0.008 * (unemployment - 6.0) + 0.12 * math.log10(gdp_safe / 10000.0)

def predict_stability(latest_record, target_year, model_name='Random Forest', shock_offsets=None):
    """
    Forecast next year's stability score based on latest observations and user scenario shifts.
    Returns clamped score [-2.5, +2.5].
    """
    shock = shock_offsets or {}
    h = max(1, target_year - latest_record.year)
    k = 0.75 if model_name == 'Random Forest' else 1.0

    # Apply scenario shifts
    inf_new = latest_record.inflation + shock.get('inflation', 0.0)
    unemp_new = max(0.0, latest_record.unemployment + shock.get('unemployment', 0.0))
    gdp_new = latest_record.gdp_per_capita * (1.0 + shock.get('gdp', 0.0) / 100.0)

    g_base = sensitivity_function(latest_record.inflation, latest_record.unemployment, latest_record.gdp_per_capita)
    g_new = sensitivity_function(inf_new, unemp_new, gdp_new)

    # Time-decayed base stability + marginal macro shock impact
    predicted = (latest_record.political_stability * (1.0 - 0.04 * h) 
                 + k * (g_new - g_base) 
                 + (-0.02 if model_name == 'Random Forest' else 0.03))
    
    # Clamp to standard Worldwide Governance Indicators scale [-2.5, +2.5]
    return max(-2.5, min(2.5, round(predicted, 2)))
```

---

## 5. Django Template & Frontend Integration Contract

### 5.1 Initial Data Injection (`templates/dashboard/index.html`)
Inject pre-fetched initial dataset using Django's built-in `json_script` tag to eliminate redundant first-load HTTP calls:
```html
{% extends 'base.html' %}
{% load static %}

{% block content %}
  {{ countries_json|json_script:"initial-countries" }}
  
  <main>
    {% include 'includes/header.html' %}
    {% include 'dashboard/page_global.html' %}
    {% include 'dashboard/page_explorer.html' %}
    {% include 'dashboard/page_trends.html' %}
    {% include 'dashboard/page_predict.html' %}
    {% include 'dashboard/page_compare.html' %}
    {% include 'dashboard/page_eval.html' %}
    {% include 'dashboard/page_data.html' %}
  </main>
{% endblock %}
```

### 5.2 Frontend Client Adapter (`static/js/api.js`)
Replaces the mock client `API` object with real calls to Django endpoints:
```javascript
// Extract CSRF cookie for safe POST requests
function getCookie(name) {
  let cookieValue = null;
  if (document.cookie && document.cookie !== '') {
    const cookies = document.cookie.split(';');
    for (let i = 0; i < cookies.length; i++) {
      const cookie = cookies[i].trim();
      if (cookie.substring(0, name.length + 1) === (name + '=')) {
        cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
        break;
      }
    }
  }
  return cookieValue;
}

const API = {
  // 1. Fetch countries list (uses cached template json_script on boot)
  async countries() {
    const el = document.getElementById('initial-countries');
    if (el) return JSON.parse(el.textContent);
    const res = await fetch('/api/countries/');
    return await res.json();
  },

  // 2. Fetch country time-series
  async series(code) {
    const res = await fetch(`/api/series/${encodeURIComponent(code)}/`);
    if (!res.ok) throw new Error('Failed to fetch country series');
    const data = await res.json();
    return data.series;
  },

  // 3. Run real prediction query
  async predict(code, year, model, offsets = {}) {
    const res = await fetch('/api/predict/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': getCookie('csrftoken'),
      },
      body: JSON.stringify({ code, year, model, offsets })
    });
    return await res.json();
  },

  // 4. Upload raw CSV file to pipeline
  async uploadCSV(formData) {
    const res = await fetch('/api/upload-csv/', {
      method: 'POST',
      headers: {
        'X-CSRFToken': getCookie('csrftoken'),
      },
      body: formData
    });
    return await res.json();
  }
};
```

---

## 6. Strict Guardrails for AI & Future Developers

1. **No Node/NPM Tooling**: Do not add `package.json`, `node_modules`, or bundlers.
2. **No Bloated ViewSets / Serializers**: Do not pull in DRF unless a third-party public API is specifically commissioned. Use native Django `JsonResponse`.
3. **No Inline Styling Sprawl**: All CSS updates belong in `static/css/tokens.css`, `static/css/layout.css`, or `static/css/components.css`.
4. **Human-Style Docstrings Only**: Keep comments concise, natural, and explanatory in plain English.
5. **Human Commit Messages**: Always format git commits in clear, natural developer phrasing (e.g., `setup django app and models`, `connect api.js to django predict view`).
