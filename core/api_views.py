"""
REST API views for PoliScope.
Provides JSON endpoints for countries, historical time-series,
real-time machine learning predictions, country comparisons,
model evaluation benchmarks, and CSV data ingestion.
"""

import csv
import json
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST
from .models import Country, CountryYearData, ScenarioPin, CrisisEvent
from .services.ml_predictor import predict_stability_detailed, predict_trajectory
from .services.ml_engine import get_model_metrics
from .services.data_cleaner import parse_and_clean_csv


@require_GET
def countries_list(request):
    """
    Returns list of all registered countries with their latest stability score,
    economic indicators, flag, and region.
    """
    countries = Country.objects.prefetch_related('series').all()
    data = []

    for c in countries:
        latest = c.series.order_by('-year').first()
        data.append({
            'code': c.code,
            'name': c.name,
            'flag': c.flag,
            'region': c.region,
            'currency_code': c.currency_code,
            'currency_symbol': c.currency_symbol,
            'exchange_rate_to_usd': c.exchange_rate_to_usd,
            'latest_stability': latest.political_stability if latest else 0.0,
            'latest_year': latest.year if latest else None,
            'gdp_per_capita': latest.gdp_per_capita if latest else 0.0,
            'inflation': latest.inflation if latest else 0.0,
            'unemployment': latest.unemployment if latest else 0.0,
            'population': latest.population if latest else 0.0,
        })

    return JsonResponse({'countries': data, 'count': len(data)})


@require_GET
def country_series(request, code):
    """
    Returns the complete chronological annual series for a specific country code,
    including historical crisis milestones and localized currency metadata.
    Example: GET /api/series/NPL/
    """
    country = Country.objects.filter(code=code.upper()).first()
    if not country:
        return JsonResponse({'error': f"Country with code '{code}' not found."}, status=404)

    raw_records = country.series.order_by('year').values(
        'year',
        'political_stability',
        'gdp_per_capita',
        'inflation',
        'unemployment',
        'population',
        'population_growth'
    )
    series_data = [
        {
            'year': r['year'],
            'y': r['year'],
            'political_stability': r['political_stability'],
            'stab': r['political_stability'],
            'gdp_per_capita': r['gdp_per_capita'],
            'gdp': r['gdp_per_capita'],
            'inflation': r['inflation'],
            'inf': r['inflation'],
            'unemployment': r['unemployment'],
            'unemp': r['unemployment'],
            'population': r['population'],
            'pop': r['population'],
            'population_growth': r['population_growth'],
            'popg': r['population_growth'],
        }
        for r in raw_records
    ]

    crises_data = [
        {
            'year': cr.year,
            'title': cr.title,
            'severity': cr.severity,
            'description': cr.description,
        }
        for cr in country.crises.all().order_by('year')
    ]

    return JsonResponse({
        'country': {
            'code': country.code,
            'name': country.name,
            'flag': country.flag,
            'region': country.region,
            'currency_code': country.currency_code,
            'currency_symbol': country.currency_symbol,
            'exchange_rate_to_usd': country.exchange_rate_to_usd,
        },
        'crises': crises_data,
        'series': series_data,
    })


@csrf_exempt
@require_POST
def predict(request):
    """
    Executes real-time machine learning prediction for a country and target year
    under custom scenario shock offsets.
    Accepts payload keys: 'shocks' or 'offsets'.
    """
    try:
        payload = json.loads(request.body)
        code = str(payload.get('code', '')).strip().upper()
        target_year = int(payload.get('year', 2024))
        model_name = payload.get('model', 'Random Forest')

        # Support both 'shocks' and 'offsets' naming conventions
        shocks = payload.get('shocks') or payload.get('offsets') or {}
        if not isinstance(shocks, dict):
            shocks = {}
    except (ValueError, KeyError, json.JSONDecodeError):
        return JsonResponse({'error': 'Invalid JSON request payload.'}, status=400)

    if not code:
        return JsonResponse({'error': 'Country code is required (e.g. {"code": "NPL"}).'}, status=400)

    latest = CountryYearData.objects.filter(country_id=code).order_by('-year').first()
    if not latest:
        return JsonResponse({'error': f"No historical data found for country '{code}'."}, status=404)

    # Run forecast via Scikit-Learn predictor
    result = predict_stability_detailed(
        latest_record=latest,
        target_year=target_year,
        model_name=model_name,
        shock_offsets=shocks
    )

    return JsonResponse(result)


@csrf_exempt
def country_trajectory(request, code):
    """
    Computes a multi-step auto-regressive trajectory forecast (1 to 5 years)
    for a sovereign nation under custom scenario shocks.
    Accepts GET (query parameters) and POST (JSON body).
    """
    code = str(code).strip().upper()
    country = Country.objects.filter(code=code).first()
    if not country:
        return JsonResponse({'error': f"Country '{code}' not found."}, status=404)

    latest = country.series.order_by('-year').first()
    if not latest:
        return JsonResponse({'error': f"No historical records found for '{code}'."}, status=404)

    steps = 3
    model_name = 'Random Forest'
    shocks = {}

    if request.method == 'POST':
        try:
            payload = json.loads(request.body)
            steps = int(payload.get('steps', 3))
            model_name = payload.get('model', 'Random Forest')
            shocks = payload.get('shocks') or payload.get('offsets') or {}
        except (ValueError, json.JSONDecodeError):
            pass
    else:
        try:
            steps = int(request.GET.get('steps', 3))
        except ValueError:
            steps = 3
        model_name = request.GET.get('model', 'Random Forest')
        shocks = {
            'inf': float(request.GET.get('inf', 0.0)),
            'unemp': float(request.GET.get('unemp', 0.0)),
            'gdp': float(request.GET.get('gdp', 0.0)),
        }

    steps = max(1, min(10, steps))

    traj = predict_trajectory(
        latest_record=latest,
        steps=steps,
        model_name=model_name,
        shock_offsets=shocks
    )

    return JsonResponse({
        'status': 'success',
        'country': {
            'code': country.code,
            'name': country.name,
            'flag': country.flag,
            'region': country.region,
        },
        'baseline_year': latest.year,
        'baseline_score': float(latest.political_stability),
        'model_used': model_name,
        'shocks_applied': shocks,
        'trajectory': traj,
    })


@require_GET
def compare_countries(request):
    """
    Compares time series and percentile metrics for up to 4 countries.
    Accepts query parameter: ?codes=NPL,MYS or ?countries=NPL,MYS
    """
    raw_query = request.GET.get('codes') or request.GET.get('countries') or ''
    codes = [c.strip().upper() for c in raw_query.split(',') if c.strip()][:4]

    if not codes:
        return JsonResponse({
            'error': 'Please provide country codes, e.g. ?codes=NPL,MYS,USA'
        }, status=400)

    results = []
    for code in codes:
        country = Country.objects.filter(code=code).first()
        if not country:
            continue

        latest = country.series.order_by('-year').first()
        history = list(country.series.order_by('year').values('year', 'political_stability'))

        results.append({
            'code': country.code,
            'name': country.name,
            'flag': country.flag,
            'region': country.region,
            'latest': {
                'year': latest.year if latest else None,
                'stability': latest.political_stability if latest else 0.0,
                'gdp': latest.gdp_per_capita if latest else 0.0,
                'inflation': latest.inflation if latest else 0.0,
                'unemployment': latest.unemployment if latest else 0.0,
                'population': latest.population if latest else 0.0,
            } if latest else None,
            'history': history,
        })

    return JsonResponse({'compared': results})


@require_GET
def model_evaluation(request):
    """
    Returns out-of-sample evaluation benchmarks (R2, MAE, RMSE) and feature importances
    for all trained machine learning models.
    """
    metrics = get_model_metrics()
    if not metrics:
        return JsonResponse({'error': 'Models have not been trained yet.'}, status=503)

    return JsonResponse(metrics)


@csrf_exempt
@require_POST
def upload_dataset(request):
    """
    Handles CSV drag-and-drop upload, performs data cleaning, interpolation,
    and updates database records when save=true.
    """
    if 'file' not in request.FILES:
        return JsonResponse({'error': 'No file uploaded in form field "file".'}, status=400)

    csv_file = request.FILES['file']
    save_to_db = request.POST.get('save', 'true').lower() in ('true', '1', 'yes')
    target_country = request.POST.get('target_country') or request.GET.get('country')

    df, error_msg, summary = parse_and_clean_csv(csv_file, save_to_db=save_to_db, target_country=target_country)
    if error_msg:
        return JsonResponse({'error': error_msg}, status=400)

    detected_str = summary.get('detected_country', 'dataset')
    return JsonResponse({
        'status': 'success',
        'message': f"Ingested {summary.get('total_rows', 0)} rows for {detected_str} from '{csv_file.name}'",
        'summary': summary,
        'columns': list(df.columns),
    })


@require_GET
def dataset_all(request):
    """
    Returns the entire time-series dataset grouped by country code
    along with full country metadata in a single fast JSON payload.
    """
    countries_qs = Country.objects.all().order_by('name')
    countries = [
        {
            'code': c.code,
            'name': c.name,
            'flag': c.flag,
            'region': c.region,
            'currency_code': c.currency_code,
            'currency_symbol': c.currency_symbol,
            'exchange_rate_to_usd': c.exchange_rate_to_usd,
        }
        for c in countries_qs
    ]

    series_qs = CountryYearData.objects.all().order_by('country_id', 'year').values(
        'country_id', 'year', 'political_stability', 'gdp_per_capita',
        'inflation', 'unemployment', 'population', 'population_growth'
    )

    db_map = {}
    for row in series_qs:
        c = row['country_id']
        if c not in db_map:
            db_map[c] = []
        db_map[c].append({
            'y': row['year'],
            'year': row['year'],
            'stab': row['political_stability'],
            'political_stability': row['political_stability'],
            'gdp': row['gdp_per_capita'],
            'gdp_per_capita': row['gdp_per_capita'],
            'inf': row['inflation'],
            'inflation': row['inflation'],
            'unemp': row['unemployment'],
            'unemployment': row['unemployment'],
            'pop': row['population'],
            'population': row['population'],
            'popg': row['population_growth'],
            'population_growth': row['population_growth'],
        })

    crises_qs = CrisisEvent.objects.all().order_by('year')
    crises_map = {}
    for cr in crises_qs:
        cid = cr.country_id
        if cid not in crises_map:
            crises_map[cid] = []
        crises_map[cid].append({
            'year': cr.year,
            'title': cr.title,
            'severity': cr.severity,
            'description': cr.description,
        })

    return JsonResponse({
        'status': 'success',
        'countries': countries,
        'dataset': db_map,
        'crises': crises_map,
        'count': len(countries),
    })


@csrf_exempt
def scenario_pins(request):
    """
    GET: Returns saved scenario pins.
    POST: Saves a new scenario simulation pin to database.
    DELETE: Clears all saved scenario pins.
    """
    if request.method == 'GET':
        pins = ScenarioPin.objects.select_related('country').order_by('-created_at')[:50]
        data = [{
            'id': p.id,
            'code': p.country.code,
            'country_code': p.country.code,
            'country_name': p.country.name,
            'flag': p.country.flag,
            'target_year': p.target_year,
            'model_name': p.model_name,
            'scenario_desc': p.scenario_desc,
            'predicted_score': p.predicted_score,
            'created_at': p.created_at.strftime('%Y-%m-%d %H:%M'),
        } for p in pins]
        return JsonResponse({'pins': data, 'count': len(data)})

    elif request.method == 'POST':
        try:
            body = json.loads(request.body)
            code = str(body.get('code', '')).strip().upper()
            country = Country.objects.filter(code=code).first()
            if not country:
                return JsonResponse({'error': f"Country '{code}' not found."}, status=404)

            pin = ScenarioPin.objects.create(
                country=country,
                target_year=int(body.get('target_year', body.get('year', 2024))),
                model_name=str(body.get('model_name', body.get('model', 'Random Forest'))),
                scenario_desc=str(body.get('scenario_desc', body.get('desc', 'Custom Shock'))),
                predicted_score=float(body.get('predicted_score', body.get('score', 0.0))),
            )
            return JsonResponse({
                'status': 'success',
                'id': pin.id,
                'message': f"Pinned scenario for {country.code} saved to database."
            }, status=201)
        except Exception as e:
            return JsonResponse({'error': f"Failed to save pin: {str(e)}"}, status=400)

    elif request.method == 'DELETE':
        deleted_count, _ = ScenarioPin.objects.all().delete()
        return JsonResponse({'status': 'success', 'cleared': deleted_count})

    return JsonResponse({'error': 'Method not allowed.'}, status=405)


@require_GET
def export_csv(request):
    """
    Exports clean sovereign time-series data or a starter template as a CSV file.
    Supports query parameters:
      - ?country=NPL : filters by specific country code.
      - ?sample=1 or ?template=1 : returns a starter 5-row CSV template for testing uploads.
    """
    sample = request.GET.get('sample', '').lower() in ('1', 'true', 'yes') or request.GET.get('template', '').lower() in ('1', 'true', 'yes')
    country_filter = request.GET.get('country', '').strip().upper()

    response = HttpResponse(content_type='text/csv; charset=utf-8')

    if sample:
        response['Content-Disposition'] = 'attachment; filename="poliscope_sample_template.csv"'
        writer = csv.writer(response)
        writer.writerow(['country_code', 'country_name', 'year', 'political_stability', 'gdp_per_capita', 'inflation', 'unemployment', 'population'])
        writer.writerow(['NPL', 'Nepal', 2020, -0.19, 1150.0, 6.1, 4.4, 29.3])
        writer.writerow(['NPL', 'Nepal', 2021, -0.25, 1220.0, 6.3, 5.1, 29.7])
        writer.writerow(['NPL', 'Nepal', 2022, -0.28, 1340.0, 7.8, 5.0, 30.1])
        writer.writerow(['NPL', 'Nepal', 2023, -0.32, 1460.0, 6.5, 4.9, 30.5])
        writer.writerow(['IND', 'India', 2023, -0.68, 2610.0, 5.4, 7.8, 1428.6])
        return response

    # Export active database records
    query = CountryYearData.objects.select_related('country').order_by('country_id', 'year')
    if country_filter:
        query = query.filter(country_id=country_filter)
        country_obj = Country.objects.filter(code=country_filter).first()
        clean_name = country_obj.name.strip().lower().replace(' ', '_') if country_obj else country_filter.lower()
        first_row = query.first()
        last_row = query.last()
        min_yr = first_row.year if first_row else 1996
        max_yr = last_row.year if last_row else 2024
        filename = f"{clean_name}_political_stability_{min_yr}_{max_yr}.csv"
    else:
        filename = "all_countries_geopolitical_stability_1996_2024.csv"

    response['Content-Disposition'] = f'attachment; filename="{filename}"'

    writer = csv.writer(response)
    writer.writerow([
        'country_code',
        'country_name',
        'region',
        'year',
        'political_stability',
        'gdp_per_capita_usd',
        'inflation_pct',
        'unemployment_pct',
        'population_millions',
        'population_growth_pct'
    ])

    for r in query:
        writer.writerow([
            r.country_id,
            r.country.name,
            r.country.region,
            r.year,
            round(float(r.political_stability), 3),
            round(float(r.gdp_per_capita), 2),
            round(float(r.inflation), 2),
            round(float(r.unemployment), 2),
            round(float(r.population), 3),
            round(float(r.population_growth), 3)
        ])

    return response
