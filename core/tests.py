"""
Comprehensive test suite for PoliScope.
Covers:
1. Core database models (Country, CountryYearData, ScenarioPin)
2. Machine learning engine and predictor services (Scikit-Learn models, shocks, metrics)
3. CSV data cleaner and ingestion pipeline (Tidy & Wide formats, missing values, boundaries)
4. REST API endpoints (/api/countries/, /api/series/, /api/predict/, /api/compare/, /api/evaluation/, /api/upload/)
5. Main dashboard view routing
"""

import io
import json
from django.test import TestCase, Client
from django.urls import reverse
from core.models import Country, CountryYearData, ScenarioPin
from core.services.ml_engine import load_model, get_model_metrics
from core.services.ml_predictor import predict_stability, predict_stability_detailed
from core.services.data_cleaner import parse_and_clean_csv


class ModelTests(TestCase):
    """Tests for database models integrity, constraints, and relationships."""

    def setUp(self):
        self.country = Country.objects.create(
            code='NPL',
            name='Nepal',
            flag='🇳🇵',
            region='Asia'
        )

    def test_country_string_representation(self):
        """Country __str__ should contain flag, name, and ISO-3 code."""
        self.assertEqual(str(self.country), '🇳🇵 Nepal (NPL)')

    def test_country_year_data_creation_and_ordering(self):
        """CountryYearData records should be correctly associated and ordered."""
        row1 = CountryYearData.objects.create(
            country=self.country,
            year=2022,
            political_stability=-0.80,
            gdp_per_capita=1300.0,
            inflation=6.5,
            unemployment=10.5,
            population=30.0,
            population_growth=0.9
        )
        row2 = CountryYearData.objects.create(
            country=self.country,
            year=2023,
            political_stability=-0.85,
            gdp_per_capita=1336.0,
            inflation=7.8,
            unemployment=11.1,
            population=30.5,
            population_growth=0.9
        )

        series = list(self.country.series.all())
        self.assertEqual(len(series), 2)
        self.assertEqual(series[0].year, 2022)
        self.assertEqual(series[1].year, 2023)
        self.assertEqual(str(row2), 'NPL (2023): Stability=-0.85')

    def test_scenario_pin_creation(self):
        """ScenarioPin should track pinned simulations."""
        pin = ScenarioPin.objects.create(
            country=self.country,
            target_year=2025,
            model_name='Random Forest',
            scenario_desc='+5% Inflation Shock',
            predicted_score=-1.10
        )
        self.assertEqual(pin.target_year, 2025)
        self.assertEqual(pin.predicted_score, -1.10)


class MLEngineAndPredictorTests(TestCase):
    """Tests for machine learning models, out-of-sample metrics, and predictor logic."""

    def setUp(self):
        self.country = Country.objects.create(
            code='MYS',
            name='Malaysia',
            flag='🇲🇾',
            region='Asia'
        )
        # Seed 3 sequential years for lag testing
        for y, stab, inf, unemp, gdp in [
            (2021, -0.40, 2.5, 4.6, 10800.0),
            (2022, -0.42, 3.4, 4.3, 11000.0),
            (2023, -0.45, 3.2, 4.5, 11200.0),
        ]:
            CountryYearData.objects.create(
                country=self.country,
                year=y,
                political_stability=stab,
                gdp_per_capita=gdp,
                inflation=inf,
                unemployment=unemp,
                population=34.0,
                population_growth=1.1
            )
        self.latest = self.country.series.order_by('-year').first()

    def test_ml_models_loading(self):
        """Models should load cleanly from disk or cache without errors."""
        rf = load_model('Random Forest')
        gb = load_model('Gradient Boosting')
        lr = load_model('Linear Regression')
        self.assertIsNotNone(rf)
        self.assertIsNotNone(gb)
        self.assertIsNotNone(lr)

    def test_model_metrics_availability(self):
        """Model metrics should report valid evaluation scores for all 3 models."""
        metrics = get_model_metrics()
        self.assertIsNotNone(metrics)
        self.assertIn('random_forest', metrics)
        self.assertIn('gradient_boosting', metrics)
        self.assertIn('linear_regression', metrics)
        self.assertGreater(metrics['random_forest']['r2_score'], 0.5)
        self.assertGreater(metrics['gradient_boosting']['r2_score'], 0.5)

    def test_predict_stability_within_wgi_bounds(self):
        """Predictions must remain strictly within official WGI range [-2.5, +2.5]."""
        score = predict_stability(
            self.latest,
            target_year=2025,
            model_name='Random Forest',
            shock_offsets={'inflation': 20.0, 'unemployment': 10.0, 'gdp': -30.0}
        )
        self.assertGreaterEqual(score, -2.5)
        self.assertLessEqual(score, 2.5)

    def test_predict_trajectory_multi_step(self):
        """Multi-step auto-regressive trajectory should project continuous multi-year steps."""
        from core.services.ml_predictor import predict_trajectory
        traj = predict_trajectory(
            self.latest,
            steps=3,
            model_name='Random Forest',
            shock_offsets={'inflation': 3.0, 'gdp': -5.0}
        )
        self.assertEqual(len(traj), 3)
        self.assertEqual(traj[0]['year'], self.latest.year + 1)
        self.assertEqual(traj[1]['year'], self.latest.year + 2)
        self.assertEqual(traj[2]['year'], self.latest.year + 3)
        for step in traj:
            self.assertGreaterEqual(step['score'], -2.5)
            self.assertLessEqual(step['score'], 2.5)
            self.assertIn('ci_lower', step)
            self.assertIn('ci_upper', step)
            self.assertLessEqual(step['ci_lower'], step['ci_upper'])

    def test_predict_stability_detailed_payload(self):
        """Detailed prediction should return delta, risk category, CI, and trajectory."""
        res = predict_stability_detailed(
            self.latest,
            target_year=2025,
            model_name='Random Forest',
            shock_offsets={'inflation': 5.0}
        )
        self.assertEqual(res['code'], 'MYS')
        self.assertIn('predicted_score', res)
        self.assertIn('delta', res)
        self.assertIn('risk_label', res)
        self.assertIn('confidence_interval', res)
        self.assertIn('trajectory', res)
        self.assertEqual(len(res['trajectory']), 3)
        self.assertIn(res['risk_label'], ['High Risk', 'Moderate Risk', 'Low Risk'])


class DataCleanerTests(TestCase):
    """Tests for CSV parsing, interpolation, outlier boundaries, and DB sync."""

    def test_clean_tidy_long_csv(self):
        """Should parse tidy format and interpolate missing intermediate values."""
        csv_content = """country_code,year,political_stability,gdp_per_capita,inflation,unemployment
ABC,2020,-0.50,5000,4.0,5.0
ABC,2021,,,4.2,5.2
ABC,2022,-0.60,5400,4.5,5.5
"""
        file_obj = io.StringIO(csv_content)
        df, err, summary = parse_and_clean_csv(file_obj, save_to_db=False)

        self.assertIsNone(err)
        self.assertEqual(len(df), 3)
        # Year 2021 stability should be linearly interpolated between -0.50 and -0.60 -> -0.55
        interpolated_stab = df.loc[df['year'] == 2021, 'political_stability'].values[0]
        self.assertAlmostEqual(interpolated_stab, -0.55, places=2)

    def test_clean_wide_world_bank_csv(self):
        """Should detect and unpivot wide format with 4-digit year columns."""
        csv_content = """country_code,indicator,2021,2022,2023
XYZ,political_stability,-1.10,-1.15,-1.20
"""
        file_obj = io.StringIO(csv_content)
        df, err, summary = parse_and_clean_csv(file_obj, save_to_db=False)

        self.assertIsNone(err)
        self.assertEqual(len(df), 3)
        self.assertIn(2021, df['year'].values)
        self.assertIn(2023, df['year'].values)

    def test_outlier_boundaries_clamping(self):
        """Extreme physical values must be clamped within sane boundaries."""
        csv_content = """country_code,year,political_stability,unemployment,inflation
EXT,2023,-4.50,-10.0,999.0
"""
        file_obj = io.StringIO(csv_content)
        df, err, _ = parse_and_clean_csv(file_obj, save_to_db=False)

        self.assertIsNone(err)
        row = df.iloc[0]
        self.assertEqual(row['political_stability'], -2.5)  # Clamped to minimum -2.5
        self.assertEqual(row['unemployment'], 0.0)          # Clamped to minimum 0.0%
        self.assertEqual(row['inflation'], 500.0)           # Clamped to maximum 500.0%

    def test_csv_database_ingestion(self):
        """When save_to_db is True, records should be saved into Country and CountryYearData."""
        csv_content = """country_code,country_name,year,political_stability,gdp_per_capita,inflation,unemployment
KOR,South Korea,2023,0.50,33000,3.5,2.7
"""
        file_obj = io.StringIO(csv_content)
        df, err, summary = parse_and_clean_csv(file_obj, save_to_db=True)

        self.assertIsNone(err)
        self.assertEqual(summary['records_created'], 1)
        self.assertTrue(Country.objects.filter(code='KOR').exists())
        self.assertTrue(CountryYearData.objects.filter(country_id='KOR', year=2023).exists())

    def test_country_detection_from_filename_when_code_missing(self):
        """When CSV lacks country_code column, infer country from filename."""
        Country.objects.get_or_create(code='NPL', defaults={'name': 'Nepal', 'flag': '🇳🇵', 'region': 'Asia'})
        csv_content = """year,political_stability,gdp_per_capita,inflation
2022,-0.28,1340,7.8
2023,-0.32,1460,6.5
"""
        file_obj = io.StringIO(csv_content)
        file_obj.name = 'nepal_political_stability_1996_2024.csv'
        df, err, summary = parse_and_clean_csv(file_obj, save_to_db=False)

        self.assertIsNone(err)
        self.assertIsNotNone(df)
        self.assertEqual(df['country_code'].iloc[0], 'NPL')
        self.assertIn('Nepal (NPL)', summary['detected_country'])

    def test_country_detection_from_target_country_param(self):
        """When CSV lacks country_code, explicit target_country param takes precedence."""
        Country.objects.get_or_create(code='IND', defaults={'name': 'India', 'flag': '🇮🇳', 'region': 'Asia'})
        csv_content = """year,political_stability,gdp_per_capita
2023,-0.68,2610
"""
        file_obj = io.StringIO(csv_content)
        file_obj.name = 'unnamed_series.csv'
        df, err, summary = parse_and_clean_csv(file_obj, save_to_db=False, target_country='IND')

        self.assertIsNone(err)
        self.assertEqual(df['country_code'].iloc[0], 'IND')
        self.assertIn('IND', summary['detected_country'])


class RestApiEndpointTests(TestCase):
    """Tests for all REST API endpoints, query params, and JSON responses."""

    def setUp(self):
        self.client = Client()
        self.nepal = Country.objects.create(code='NPL', name='Nepal', flag='🇳🇵', region='Asia')
        self.malaysia = Country.objects.create(code='MYS', name='Malaysia', flag='🇲🇾', region='Asia')

        CountryYearData.objects.create(
            country=self.nepal,
            year=2023,
            political_stability=-0.85,
            gdp_per_capita=1336.0,
            inflation=7.8,
            unemployment=11.1,
            population=30.0,
            population_growth=0.9
        )
        CountryYearData.objects.create(
            country=self.malaysia,
            year=2023,
            political_stability=-0.45,
            gdp_per_capita=11200.0,
            inflation=3.2,
            unemployment=4.5,
            population=34.0,
            population_growth=1.1
        )

    def test_api_countries_list(self):
        """GET /api/countries/ should return registered countries with status 200."""
        response = self.client.get(reverse('core:api_countries'))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['count'], 2)
        codes = [c['code'] for c in data['countries']]
        self.assertIn('NPL', codes)
        self.assertIn('MYS', codes)

    def test_api_country_series_success(self):
        """GET /api/series/NPL/ should return chronological time-series."""
        response = self.client.get(reverse('core:api_series', kwargs={'code': 'NPL'}))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['country']['code'], 'NPL')
        self.assertEqual(len(data['series']), 1)
        self.assertEqual(data['series'][0]['political_stability'], -0.85)

    def test_api_country_series_404(self):
        """GET /api/series/XYZ/ should return 404 for unknown country."""
        response = self.client.get(reverse('core:api_series', kwargs={'code': 'XYZ'}))
        self.assertEqual(response.status_code, 404)
        self.assertIn('error', response.json())

    def test_api_predict_with_shocks(self):
        """POST /api/predict/ with shocks should return forecast score and delta."""
        payload = {
            'code': 'NPL',
            'year': 2025,
            'model': 'Random Forest',
            'shocks': {'inflation': 4.5, 'unemployment': 1.0, 'gdp': -5.0}
        }
        response = self.client.post(
            reverse('core:api_predict'),
            data=json.dumps(payload),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['code'], 'NPL')
        self.assertIn('predicted_score', data)
        self.assertIn('delta', data)

    def test_api_predict_with_offsets(self):
        """POST /api/predict/ with offsets keyword should also succeed seamlessly."""
        payload = {
            'code': 'MYS',
            'year': 2024,
            'model': 'Linear Regression',
            'offsets': {'inf': 2.0, 'unemp': 0.5}
        }
        response = self.client.post(
            reverse('core:api_predict'),
            data=json.dumps(payload),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['code'], 'MYS')

    def test_api_predict_invalid_payload(self):
        """POST /api/predict/ with invalid JSON should return 400."""
        response = self.client.post(
            reverse('core:api_predict'),
            data="not a valid json",
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)

    def test_api_compare_with_codes_param(self):
        """GET /api/compare/?codes=NPL,MYS should compare requested nations."""
        response = self.client.get(reverse('core:api_compare') + '?codes=NPL,MYS')
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(len(data['compared']), 2)

    def test_api_compare_with_countries_param(self):
        """GET /api/compare/?countries=NPL should also work via countries alias."""
        response = self.client.get(reverse('core:api_compare') + '?countries=NPL')
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(len(data['compared']), 1)

    def test_api_compare_missing_param(self):
        """GET /api/compare/ without params should return 400."""
        response = self.client.get(reverse('core:api_compare'))
        self.assertEqual(response.status_code, 400)

    def test_api_evaluation(self):
        """GET /api/evaluation/ should return real model evaluation metrics."""
        response = self.client.get(reverse('core:api_evaluation'))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn('random_forest', data)
        self.assertIn('linear_regression', data)

    def test_api_upload_csv(self):
        """POST /api/upload/ should parse and return summary of uploaded CSV."""
        csv_file = io.BytesIO(b"country_code,year,political_stability\nIND,2023,-0.90\n")
        csv_file.name = 'sample.csv'
        response = self.client.post(reverse('core:api_upload'), {'file': csv_file, 'save': 'false'})
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['status'], 'success')
        self.assertIn('detected_country', data['summary'])

    def test_api_upload_missing_file(self):
        """POST /api/upload/ without file field should return 400."""
        response = self.client.post(reverse('core:api_upload'), {})
        self.assertEqual(response.status_code, 400)

    def test_api_dataset_all(self):
        """GET /api/dataset/ should return all countries and time-series map."""
        response = self.client.get(reverse('core:api_dataset'))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['status'], 'success')
        self.assertIn('countries', data)
        self.assertIn('dataset', data)

    def test_api_pins_crud(self):
        """Test GET, POST, and DELETE on /api/pins/."""
        # 1. Post a pin
        post_res = self.client.post(
            reverse('core:api_pins'),
            data=json.dumps({
                'code': 'NPL',
                'target_year': 2025,
                'model_name': 'Random Forest',
                'scenario_desc': 'Recession',
                'predicted_score': -1.05
            }),
            content_type='application/json'
        )
        self.assertEqual(post_res.status_code, 201)

        # 2. Get pins
        get_res = self.client.get(reverse('core:api_pins'))
        self.assertEqual(get_res.status_code, 200)
        pins = get_res.json()['pins']
        self.assertEqual(len(pins), 1)
        self.assertEqual(pins[0]['code'], 'NPL')

        # 3. Delete pins
        del_res = self.client.delete(reverse('core:api_pins'))
        self.assertEqual(del_res.status_code, 200)
        self.assertEqual(del_res.json()['status'], 'success')

    def test_country_currency_and_crisis_events(self):
        """Test country currency fields and CrisisEvent creation."""
        from core.models import CrisisEvent
        self.nepal.currency_code = 'NPR'
        self.nepal.currency_symbol = 'रू'
        self.nepal.exchange_rate_to_usd = 134.8
        self.nepal.save()

        crisis = CrisisEvent.objects.create(
            country=self.nepal,
            year=2015,
            title='Gorkha Earthquake',
            severity='high',
            description='7.8 magnitude earthquake'
        )
        self.assertEqual(str(crisis), 'NPL (2015): Gorkha Earthquake')

        # Test country_series API returns currency and crises
        res = self.client.get(reverse('core:api_series', kwargs={'code': 'NPL'}))
        self.assertEqual(res.status_code, 200)
        data = res.json()
        self.assertEqual(data['country']['currency_code'], 'NPR')
        self.assertEqual(data['country']['currency_symbol'], 'रू')
        self.assertEqual(len(data['crises']), 1)
        self.assertEqual(data['crises'][0]['title'], 'Gorkha Earthquake')

    def test_api_trajectory_endpoint(self):
        """Test GET and POST /api/trajectory/<str:code>/ endpoints."""
        # 1. GET trajectory
        res = self.client.get(reverse('core:api_trajectory', kwargs={'code': 'NPL'}) + '?steps=3&model=Random+Forest')
        self.assertEqual(res.status_code, 200)
        data = res.json()
        self.assertEqual(data['status'], 'success')
        self.assertEqual(data['country']['code'], 'NPL')
        self.assertEqual(len(data['trajectory']), 3)

        # 2. POST trajectory with shocks
        post_res = self.client.post(
            reverse('core:api_trajectory', kwargs={'code': 'NPL'}),
            data=json.dumps({'steps': 3, 'model': 'Gradient Boosting', 'shocks': {'inf': 4.0}}),
            content_type='application/json'
        )
        self.assertEqual(post_res.status_code, 200)
        post_data = post_res.json()
        self.assertEqual(post_data['status'], 'success')
        self.assertEqual(len(post_data['trajectory']), 3)
        self.assertEqual(post_data['model_used'], 'Gradient Boosting')

    def test_export_csv_endpoints(self):
        """Test CSV download endpoints: full database, sample template, and country-filtered."""
        # 1. Full database CSV
        res = self.client.get(reverse('core:api_export_csv'))
        self.assertEqual(res.status_code, 200)
        self.assertTrue(res['Content-Type'].startswith('text/csv'))
        self.assertIn('attachment; filename="all_countries_geopolitical_stability_1996_2024.csv"', res['Content-Disposition'])
        content = res.content.decode('utf-8')
        self.assertTrue(content.startswith('country_code,country_name,region,year'))
        self.assertIn('Nepal', content)

        # 2. Sample template CSV
        sample_res = self.client.get(reverse('core:api_export_csv') + '?sample=1')
        self.assertEqual(sample_res.status_code, 200)
        self.assertIn('attachment; filename="poliscope_sample_template.csv"', sample_res['Content-Disposition'])
        sample_content = sample_res.content.decode('utf-8')
        self.assertIn('country_code,country_name,year,political_stability', sample_content)

        # 3. Country-filtered CSV
        filtered_res = self.client.get(reverse('core:api_export_csv') + '?country=NPL')
        self.assertEqual(filtered_res.status_code, 200)
        self.assertIn('attachment; filename="nepal_political_stability_2023_2023.csv"', filtered_res['Content-Disposition'])


class DashboardViewTests(TestCase):
    """Tests for main HTML view routing."""

    def test_dashboard_homepage_renders(self):
        """GET / should render index.html template with 200 status."""
        client = Client()
        response = client.get(reverse('core:index'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'dashboard/index.html')

    def test_country_dossier_view(self):
        """GET /report/<code>/ should render dossier.html with country intelligence metrics."""
        from core.models import Country, CountryYearData
        country = Country.objects.create(
            code='FRA',
            name='France',
            flag='🇫🇷',
            region='Europe',
            currency_code='EUR',
            currency_symbol='€',
            exchange_rate_to_usd=0.92
        )
        CountryYearData.objects.create(
            country=country,
            year=2023,
            political_stability=0.65,
            gdp_per_capita=44000.0,
            inflation=5.7,
            unemployment=7.4,
            population=67.8,
            population_growth=0.3
        )

        client = Client()
        res = client.get(reverse('core:country_dossier', kwargs={'code': 'FRA'}))
        self.assertEqual(res.status_code, 200)
        self.assertTemplateUsed(res, 'dashboard/dossier.html')
        self.assertContains(res, 'France')
        self.assertContains(res, 'FRA')
        self.assertContains(res, '44,000')

    def test_country_dossier_nonexistent_returns_404(self):
        """GET /report/UNKNOWN/ should return 404."""
        client = Client()
        res = client.get(reverse('core:country_dossier', kwargs={'code': 'UNKNOWN'}))
        self.assertEqual(res.status_code, 404)
