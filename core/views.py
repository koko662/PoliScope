from django.shortcuts import render, get_object_or_404
from django.http import Http404
from django.utils import timezone
from .models import Country, CountryYearData, CrisisEvent
from .services.ml_predictor import predict_trajectory
from .services.ml_engine import get_model_metrics


def index(request):
    """
    Render the main single-page analytics dashboard.
    Loads country metadata and default view parameters.
    """
    return render(request, 'dashboard/index.html')


def country_dossier(request, code):
    """
    Renders a print-ready Executive Country Intelligence Dossier
    for policymakers, analysts, and institutional stakeholders.
    Includes sovereign profile, macro KPIs, local currency conversions,
    historical crisis milestones, and 3-year ML forecasts with confidence bounds.
    """
    code = str(code).strip().upper()
    country = get_object_or_404(Country, code=code)

    series = list(country.series.order_by('year'))
    if not series:
        raise Http404(f"No historical records found for {code}.")

    latest = series[-1]
    first_rec = series[0]

    # Calculate 10-year historical change if available
    ten_yr_rec = next((r for r in reversed(series) if r.year <= latest.year - 10), first_rec)
    ten_yr_delta = round(float(latest.political_stability - ten_yr_rec.political_stability), 2)

    # Historical min and max
    stab_values = [float(r.political_stability) for r in series]
    hist_min = min(stab_values)
    hist_max = max(stab_values)

    # Risk level classification
    score = float(latest.political_stability)
    if score < -0.75:
        risk_label = "High Geopolitical Risk"
        risk_class = "bad"
        risk_color = "#ef4444"
    elif score >= 0.25:
        risk_label = "Low Geopolitical Risk"
        risk_class = "ok"
        risk_color = "#10b981"
    else:
        risk_label = "Moderate Geopolitical Risk"
        risk_class = "wa"
        risk_color = "#f59e0b"

    # Formatted GDP string
    formatted_gdp = f"${round(float(latest.gdp_per_capita)):,}"

    # Local currency representation
    local_gdp = None
    if country.exchange_rate_to_usd and country.exchange_rate_to_usd > 0:
        local_val = round(float(latest.gdp_per_capita) * float(country.exchange_rate_to_usd))
        local_gdp = f"{country.currency_symbol or ''} {local_val:,} {country.currency_code or ''}".strip()

    # 3-Year Machine Learning Trajectory
    trajectory = predict_trajectory(latest, steps=3, model_name='Random Forest')

    # Historical crises
    crises = country.crises.all().order_by('-year')

    # Global ranking among all countries for latest year
    all_latest = CountryYearData.objects.filter(year=latest.year).order_by('-political_stability')
    rank = None
    total_countries = all_latest.count()
    for idx, r in enumerate(all_latest, 1):
        if r.country_id == country.code:
            rank = idx
            break

    context = {
        'country': country,
        'latest': latest,
        'series': series,
        'first_year': first_rec.year,
        'latest_year': latest.year,
        'ten_yr_delta': ten_yr_delta,
        'ten_yr_year': ten_yr_rec.year,
        'hist_min': hist_min,
        'hist_max': hist_max,
        'score': score,
        'risk_label': risk_label,
        'risk_class': risk_class,
        'risk_color': risk_color,
        'formatted_gdp': formatted_gdp,
        'local_gdp': local_gdp,
        'trajectory': trajectory,
        'crises': crises,
        'rank': rank,
        'total_countries': total_countries,
        'generated_at': timezone.now().strftime("%Y-%m-%d %H:%M UTC"),
        'auto_print': request.GET.get('print', '').lower() in ('1', 'true', 'yes'),
    }
    return render(request, 'dashboard/dossier.html', context)


