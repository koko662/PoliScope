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

    code = models.CharField(max_length=3, primary_key=True, help_text="ISO-3 Country Code (e.g. NPL, USA)")
    name = models.CharField(max_length=100)
    flag = models.CharField(max_length=10, help_text="Unicode flag emoji (e.g. 🇳🇵)")
    region = models.CharField(max_length=30, choices=REGION_CHOICES, default='Other')
    currency_code = models.CharField(max_length=5, default='USD', help_text="ISO currency code (e.g. NPR, USD, EUR)")
    currency_symbol = models.CharField(max_length=10, default='$', help_text="Currency symbol (e.g. रू, $, €, ₹)")
    exchange_rate_to_usd = models.FloatField(default=1.0, help_text="Units of local currency per 1 USD")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Countries'

    def __str__(self):
        return f"{self.flag} {self.name} ({self.code})"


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

    def __str__(self):
        return f"{self.country.code} {self.target_year} ({self.model_name}): {self.predicted_score}"


class CrisisEvent(models.Model):
    """
    Historical crisis events, political shocks, or conflicts for a nation.
    Displayed on country timeline charts as contextual flags.
    """
    SEVERITY_CHOICES = [
        ('high', 'High Severity'),
        ('medium', 'Medium Severity'),
        ('low', 'Low Severity'),
    ]

    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='crises')
    year = models.IntegerField(db_index=True)
    title = models.CharField(max_length=150)
    severity = models.CharField(max_length=10, choices=SEVERITY_CHOICES, default='medium')
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['country', 'year']
        verbose_name_plural = 'Crisis Events'

    def __str__(self):
        return f"{self.country.code} ({self.year}): {self.title}"
