from django.urls import path
from . import views
from . import api_views

app_name = 'core'

urlpatterns = [
    # Main Dashboard Page & Reports
    path('', views.index, name='index'),
    path('report/<str:code>/', views.country_dossier, name='country_dossier'),

    # JSON Data Endpoints
    path('api/countries/', api_views.countries_list, name='api_countries'),
    path('api/series/<str:code>/', api_views.country_series, name='api_series'),
    path('api/dataset/', api_views.dataset_all, name='api_dataset'),
    path('api/predict/', api_views.predict, name='api_predict'),
    path('api/trajectory/<str:code>/', api_views.country_trajectory, name='api_trajectory'),
    path('api/compare/', api_views.compare_countries, name='api_compare'),
    path('api/evaluation/', api_views.model_evaluation, name='api_evaluation'),
    path('api/upload/', api_views.upload_dataset, name='api_upload'),
    path('api/export/csv/', api_views.export_csv, name='api_export_csv'),
    path('api/pins/', api_views.scenario_pins, name='api_pins'),
]
