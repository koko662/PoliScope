from django.core.management.base import BaseCommand
from core.models import Country, CountryYearData

DEMO_COUNTRIES = [
    ('MYS', 'Malaysia', '🇲🇾', 'Asia', -0.45, 11200, 3.2, 4.5, 34.0, 1.1),
    ('NPL', 'Nepal', '🇳🇵', 'Asia', -0.85, 1336, 7.8, 11.1, 30.0, 0.9),
    ('USA', 'United States', '🇺🇸', 'Americas', 0.10, 76300, 4.1, 3.6, 335.0, 0.5),
    ('IND', 'India', '🇮🇳', 'Asia', -0.90, 2500, 5.4, 4.2, 1430.0, 0.8),
    ('PAK', 'Pakistan', '🇵🇰', 'Asia', -2.00, 1400, 29.0, 5.5, 240.0, 1.9),
    ('BGD', 'Bangladesh', '🇧🇩', 'Asia', -0.90, 2500, 9.0, 5.0, 172.0, 1.0),
    ('LKA', 'Sri Lanka', '🇱🇰', 'Asia', -0.30, 3800, 17.0, 5.0, 22.0, 0.5),
    ('CHN', 'China', '🇨🇳', 'Asia', -0.40, 12600, 0.2, 5.0, 1410.0, 0.0),
    ('JPN', 'Japan', '🇯🇵', 'Asia', 1.00, 33800, 3.3, 2.6, 124.0, -0.5),
    ('KOR', 'South Korea', '🇰🇷', 'Asia', 0.50, 33100, 3.6, 2.7, 52.0, 0.0),
    ('SGP', 'Singapore', '🇸🇬', 'Asia', 1.40, 82000, 4.8, 1.9, 5.9, 0.9),
    ('THA', 'Thailand', '🇹🇭', 'Asia', -0.30, 7200, 1.2, 1.0, 72.0, 0.2),
    ('IDN', 'Indonesia', '🇮🇩', 'Asia', -0.20, 4900, 3.7, 3.5, 277.0, 0.9),
    ('PHL', 'Philippines', '🇵🇭', 'Asia', -0.90, 3500, 6.0, 4.5, 115.0, 1.5),
    ('VNM', 'Vietnam', '🇻🇳', 'Asia', 0.20, 4300, 3.3, 2.3, 99.0, 0.8),
    ('AUS', 'Australia', '🇦🇺', 'Oceania', 0.90, 65000, 5.6, 3.7, 26.0, 1.5),
    ('NZL', 'New Zealand', '🇳🇿', 'Oceania', 1.20, 48000, 5.7, 3.7, 5.2, 1.5),
    ('GBR', 'United Kingdom', '🇬🇧', 'Europe', 0.30, 48900, 7.3, 4.0, 68.0, 0.6),
    ('DEU', 'Germany', '🇩🇪', 'Europe', 0.60, 52800, 6.0, 3.0, 84.0, 0.1),
    ('FRA', 'France', '🇫🇷', 'Europe', 0.00, 44400, 5.7, 7.3, 68.0, 0.2),
    ('ITA', 'Italy', '🇮🇹', 'Europe', 0.40, 38400, 5.9, 7.7, 59.0, -0.2),
    ('BRA', 'Brazil', '🇧🇷', 'Americas', -0.30, 10000, 4.6, 8.0, 216.0, 0.5),
    ('MEX', 'Mexico', '🇲🇽', 'Americas', -0.60, 13800, 5.5, 3.0, 128.0, 0.7),
    ('ZAF', 'South Africa', '🇿🇦', 'Africa', -0.60, 6200, 6.0, 32.0, 60.0, 0.8),
    ('NGA', 'Nigeria', '🇳🇬', 'Africa', -1.90, 1600, 24.0, 4.0, 223.0, 2.4),
    ('EGY', 'Egypt', '🇪🇬', 'Africa', -1.00, 3500, 24.0, 7.0, 112.0, 1.6),
    ('TUR', 'Türkiye', '🇹🇷', 'Middle East', -1.20, 12700, 53.0, 9.4, 85.0, 0.5),
    ('UKR', 'Ukraine', '🇺🇦', 'Europe', -2.00, 5200, 12.9, 19.0, 37.0, -1.0),
    ('IRQ', 'Iraq', '🇮🇶', 'Middle East', -2.00, 5600, 4.5, 15.0, 45.0, 2.0),
    ('ESP', 'Spain', '🇪🇸', 'Europe', 0.50, 42000, 3.5, 11.0, 48.0, 0.1),
    ('NLD', 'Netherlands', '🇳🇱', 'Europe', 0.80, 62000, 4.0, 3.5, 17.5, 0.4),
    ('POL', 'Poland', '🇵🇱', 'Europe', 0.40, 21000, 11.0, 2.8, 37.0, -0.1),
    ('SWE', 'Sweden', '🇸🇪', 'Europe', 1.10, 61000, 8.5, 7.7, 10.5, 0.5),
    ('NOR', 'Norway', '🇳🇴', 'Europe', 1.20, 89000, 5.8, 3.6, 5.5, 0.7),
    ('CAN', 'Canada', '🇨🇦', 'Americas', 1.00, 55000, 3.9, 5.0, 39.0, 0.8),
    ('ARG', 'Argentina', '🇦🇷', 'Americas', -0.50, 13500, 133.0, 5.7, 46.0, 0.6),
    ('CHL', 'Chile', '🇨🇱', 'Americas', 0.30, 17000, 11.6, 8.7, 19.6, 0.7),
    ('SAU', 'Saudi Arabia', '🇸🇦', 'Middle East', -0.60, 30000, 2.3, 4.8, 36.0, 1.5),
    ('ISR', 'Israel', '🇮🇱', 'Middle East', -1.10, 55000, 4.2, 3.4, 9.8, 1.4),
    ('KEN', 'Kenya', '🇰🇪', 'Africa', -0.80, 2100, 7.7, 5.5, 55.0, 1.9),
    ('GHA', 'Ghana', '🇬🇭', 'Africa', -0.20, 2400, 38.0, 3.0, 34.0, 1.8),
]

class Command(BaseCommand):
    help = 'Seeds initial 40+ countries and macroeconomic indicator time-series into SQLite database.'

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE('Starting PoliScope demo data ingestion...'))

        created_countries = 0
        created_records = 0

        for code, name, flag, region, stab, gdp, inf, unemp, pop, pop_growth in DEMO_COUNTRIES:
            country, is_new = Country.objects.get_or_create(
                code=code,
                defaults={
                    'name': name,
                    'flag': flag,
                    'region': region,
                }
            )
            if is_new:
                created_countries += 1

            # Seed annual series from 2000 to 2023 with realistic trajectory
            for idx, y in enumerate(range(2000, 2024)):
                growth_factor = 1.0 - (2023 - y) * 0.02
                gdp_val = max(500.0, gdp * max(0.4, growth_factor))
                stab_val = max(-2.5, min(2.5, stab + (idx % 5 - 2) * 0.04))
                inf_val = max(0.5, inf + (idx % 3 - 1) * 0.6)
                unemp_val = max(1.0, unemp + (idx % 4 - 2) * 0.3)
                pop_val = max(1.0, pop * (1.0 - (2023 - y) * 0.01))

                _, data_new = CountryYearData.objects.update_or_create(
                    country=country,
                    year=y,
                    defaults={
                        'political_stability': round(stab_val, 2),
                        'gdp_per_capita': round(gdp_val, 2),
                        'inflation': round(inf_val, 2),
                        'unemployment': round(unemp_val, 2),
                        'population': round(pop_val, 2),
                        'population_growth': pop_growth,
                    }
                )
                if data_new:
                    created_records += 1

        self.stdout.write(self.style.SUCCESS(
            f"Successfully seeded {created_countries} new countries and {created_records} annual observation records!"
        ))
