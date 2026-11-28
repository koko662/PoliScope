from django.contrib import admin
from .models import Country, CountryYearData, ScenarioPin, CrisisEvent

@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ('code', 'flag', 'name', 'region', 'currency_code', 'currency_symbol', 'created_at')
    search_fields = ('code', 'name')
    list_filter = ('region', 'currency_code')

@admin.register(CountryYearData)
class CountryYearDataAdmin(admin.ModelAdmin):
    list_display = ('country', 'year', 'political_stability', 'gdp_per_capita', 'inflation', 'unemployment')
    list_filter = ('country__region', 'year')
    search_fields = ('country__name', 'country__code')

@admin.register(ScenarioPin)
class ScenarioPinAdmin(admin.ModelAdmin):
    list_display = ('country', 'target_year', 'model_name', 'predicted_score', 'created_at')
    list_filter = ('model_name', 'target_year')

@admin.register(CrisisEvent)
class CrisisEventAdmin(admin.ModelAdmin):
    list_display = ('country', 'year', 'title', 'severity', 'created_at')
    list_filter = ('severity', 'year', 'country__region')
    search_fields = ('country__name', 'country__code', 'title')
