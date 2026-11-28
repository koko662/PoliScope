"""
World Bank Live API Harvester and Currency / Crisis Management Service for PoliScope.
Fetches official macroeconomic indicators and Worldwide Governance Indicators (WGI)
directly from the World Bank REST API (https://api.worldbank.org/v2/).
"""

import urllib.request
import json
import logging
import pandas as pd
import numpy as np
from core.models import Country, CountryYearData, CrisisEvent

logger = logging.getLogger(__name__)

# Indicator codes in World Bank API
WB_INDICATORS = {
    'political_stability': 'GOV_WGI_PV.EST',  # Worldwide Governance Indicators (WGI) Source 3
    'gdp_per_capita': 'NY.GDP.PCAP.CD',       # GDP per capita (current US$)
    'inflation': 'FP.CPI.TOTL.ZG',            # Inflation, consumer prices (annual %)
    'unemployment': 'SL.UEM.TOTL.ZS',         # Unemployment, total (% of total labor force)
    'population': 'SP.POP.TOTL',              # Population, total
    'population_growth': 'SP.POP.GROW',       # Population growth (annual %)
}

# Currency metadata: (currency_code, symbol, approx units per 1 USD)
CURRENCY_MAP = {
    'NPL': ('NPR', 'रू', 134.8),
    'IND': ('INR', '₹', 84.1),
    'USA': ('USD', '$', 1.0),
    'GBR': ('GBP', '£', 0.79),
    'DEU': ('EUR', '€', 0.92),
    'FRA': ('EUR', '€', 0.92),
    'ITA': ('EUR', '€', 0.92),
    'ESP': ('EUR', '€', 0.92),
    'NLD': ('EUR', '€', 0.92),
    'JPN': ('JPY', '¥', 152.0),
    'CHN': ('CNY', '¥', 7.23),
    'KOR': ('KRW', '₩', 1370.0),
    'SGP': ('SGD', 'S$', 1.34),
    'MYS': ('MYR', 'RM', 4.45),
    'THA': ('THB', '฿', 34.5),
    'IDN': ('IDR', 'Rp', 15800.0),
    'PHL': ('PHP', '₱', 58.2),
    'VNM': ('VND', '₫', 25000.0),
    'PAK': ('PKR', '₨', 278.0),
    'BGD': ('BDT', '৳', 120.0),
    'LKA': ('LKR', 'Rs', 295.0),
    'AUS': ('AUD', 'A$', 1.52),
    'NZL': ('NZD', 'NZ$', 1.66),
    'BRA': ('BRL', 'R$', 5.65),
    'MEX': ('MXN', 'Mex$', 19.8),
    'CAN': ('CAD', 'CA$', 1.38),
    'ZAF': ('ZAR', 'R', 17.6),
    'NGA': ('NGN', '₦', 1650.0),
    'EGY': ('EGP', 'E£', 48.5),
    'TUR': ('TRY', '₺', 34.2),
    'UKR': ('UAH', '₴', 41.2),
    'IRQ': ('IQD', 'د.ع', 1310.0),
    'SAU': ('SAR', '﷼', 3.75),
    'ISR': ('ILS', '₪', 3.72),
    'KEN': ('KES', 'KSh', 129.0),
    'GHA': ('GHS', 'GH₵', 16.0),
    'ARG': ('ARS', '$', 980.0),
    'CHL': ('CLP', 'CLP$', 940.0),
    'SWE': ('SEK', 'kr', 10.6),
    'NOR': ('NOK', 'kr', 10.9),
    'POL': ('PLN', 'zł', 4.02),
}

# Historical crisis events for contextual timeline annotations
CURATED_CRISES = {
    'NPL': [
        (2001, 'Royal Massacre & Emergency', 'high', 'Massacre of King Birendra and royal family followed by nationwide state of emergency.'),
        (2006, 'People’s Movement II & Peace Accord', 'medium', 'Mass democratic movement leading to abolition of monarchy and signing of CPA.'),
        (2015, 'Gorkha Earthquake & Border Blockade', 'high', '7.8 magnitude catastrophic earthquake and subsequent southern border economic blockade.'),
        (2020, 'COVID-19 Economic & Remittance Disruption', 'medium', 'Lockdowns shuttered tourism and disrupted overseas workers remittances.'),
    ],
    'USA': [
        (2001, 'September 11 Attacks & War on Terror', 'high', 'Major coordinated terrorist strikes causing national security overhaul.'),
        (2008, 'Lehman Collapse & Great Recession', 'high', 'Subprime mortgage crisis triggering worst global financial downturn since 1929.'),
        (2020, 'COVID-19 Pandemic & Social Turmoil', 'medium', 'Severe economic contractions, stimulus surges, and widespread domestic protests.'),
    ],
    'IND': [
        (2008, 'Mumbai Terror Attacks & Global Credit Crisis', 'high', 'Terror strikes in financial capital paired with global liquidity crunch.'),
        (2016, 'National Demonetization Shock', 'medium', 'Abrupt invalidation of high-denomination banknotes impacting informal economy.'),
        (2020, 'COVID-19 National Lockdown Shock', 'high', 'Immediate nationwide shutdown creating domestic migrant and economic crisis.'),
    ],
    'GBR': [
        (2008, 'UK Banking Bailouts & Recession', 'high', 'Nationalization of Northern Rock and severe banking liquidity crisis.'),
        (2016, 'Brexit Referendum & Institutional Realignment', 'medium', 'Historic vote to exit European Union triggering political volatility.'),
        (2022, 'Gilt Market Crisis & Premiership Resignations', 'medium', 'Fiscal announcement shock rattling sovereign bond markets and pound sterling.'),
    ],
    'UKR': [
        (2004, 'Orange Revolution', 'medium', 'Mass civil demonstrations against disputed presidential election results.'),
        (2014, 'Euromaidan & Crimean Annexation', 'high', 'Revolution of Dignity followed by annexation of Crimea and Donbas conflict.'),
        (2022, 'Full-Scale Interstate Armed Conflict', 'high', 'Massive military conflict causing severe institutional and human displacement.'),
    ],
    'LKA': [
        (2009, 'End of 26-Year Civil War', 'medium', 'Military conclusion of longstanding armed conflict with Tamil Tigers.'),
        (2019, 'Easter Sunday Terror Attacks', 'high', 'Terror bombings hitting hospitality and tourism sectors.'),
        (2022, 'Sovereign Debt Default & Aragalaya Protests', 'high', 'Severe foreign exchange insolvency, mass protests, and leadership ouster.'),
    ],
    'TUR': [
        (2001, 'Turkish Financial & Banking Crisis', 'high', 'Severe currency devaluation leading to comprehensive IMF restructuring.'),
        (2016, 'Coup Attempt & State of Emergency', 'high', 'Failed military coup attempt followed by presidential constitutional overhaul.'),
        (2018, 'Lira Currency & Debt Crisis', 'medium', 'Geopolitical frictions and interest rate tensions triggering currency drops.'),
    ],
    'PAK': [
        (2007, 'Assassination of Benazir Bhutto', 'high', 'Tragic assassination triggering nationwide unrest and political transition.'),
        (2008, 'Balance of Payments Crisis & IMF Program', 'medium', 'Foreign exchange reserve exhaustion necessitating IMF stabilization.'),
        (2022, 'Catastrophic Monsoonal Inundations & Political Crisis', 'high', 'Historic floods submerging one-third of territory alongside political instability.'),
    ],
}


def sync_country_currency_metadata():
    """
    Updates all Country records with their localized currency symbols,
    ISO codes, and approximate USD exchange rate values.
    """
    updated = 0
    for code, (curr_code, symbol, rate) in CURRENCY_MAP.items():
        try:
            country = Country.objects.filter(code=code).first()
            if country:
                country.currency_code = curr_code
                country.currency_symbol = symbol
                country.exchange_rate_to_usd = rate
                country.save(update_fields=['currency_code', 'currency_symbol', 'exchange_rate_to_usd'])
                updated += 1
        except Exception as e:
            logger.error(f"Error updating currency for {code}: {e}")
    return updated


def seed_crisis_events(target_code=None):
    """
    Populates curated historical crisis events into the CrisisEvent model.
    """
    created_count = 0
    codes = [target_code.upper()] if target_code else CURATED_CRISES.keys()

    for code in codes:
        country = Country.objects.filter(code=code).first()
        if not country or code not in CURATED_CRISES:
            continue

        for year, title, severity, desc in CURATED_CRISES[code]:
            obj, is_new = CrisisEvent.objects.get_or_create(
                country=country,
                year=year,
                title=title,
                defaults={
                    'severity': severity,
                    'description': desc,
                }
            )
            if is_new:
                created_count += 1

    return created_count


def fetch_indicator_series(country_code, indicator_id, start_year=1996, end_year=2024):
    """
    Queries World Bank API for a single country and indicator.
    Returns dictionary mapping integer year -> float value.
    """
    url = f"https://api.worldbank.org/v2/country/{country_code}/indicator/{indicator_id}?format=json&per_page=100"
    req = urllib.request.Request(url, headers={'User-Agent': 'PoliScope/2.0 (Academic Macro Analysis)'})

    try:
        with urllib.request.urlopen(req, timeout=12) as response:
            payload = json.loads(response.read().decode('utf-8'))
            if len(payload) < 2 or not payload[1]:
                return {}

            year_map = {}
            for item in payload[1]:
                try:
                    val = item.get('value')
                    yr = int(item.get('date', 0))
                    if start_year <= yr <= end_year and val is not None:
                        year_map[yr] = float(val)
                except (ValueError, TypeError):
                    continue
            return year_map
    except Exception as e:
        logger.warning(f"Failed to fetch {indicator_id} for {country_code}: {e}")
        return {}


def ingest_country_from_worldbank(country_code, start_year=1996, end_year=2024):
    """
    Fetches all 6 official macroeconomic and political stability indicators
    from World Bank API, interpolates missing observations, and updates CountryYearData.
    """
    country_code = country_code.upper().strip()
    country = Country.objects.filter(code=country_code).first()
    if not country:
        return 0, f"Country '{country_code}' is not registered in PoliScope database."

    # Fetch all 6 indicator maps
    series_by_indicator = {}
    for field_name, ind_id in WB_INDICATORS.items():
        series_by_indicator[field_name] = fetch_indicator_series(country_code, ind_id, start_year, end_year)

    # Construct complete annual dataframe
    years = list(range(start_year, end_year + 1))
    df = pd.DataFrame({'year': years})

    for field_name in WB_INDICATORS.keys():
        m = series_by_indicator[field_name]
        df[field_name] = df['year'].map(m)

    # If political stability is completely missing from API, don't overwrite with nulls
    if df['political_stability'].dropna().empty:
        return 0, f"World Bank returned no political stability indicators for {country_code}."

    # Population unit scaling: total population to millions
    if not df['population'].dropna().empty:
        # Check if values are in raw units (e.g. 30,000,000)
        median_pop = df['population'].dropna().median()
        if median_pop > 10000:
            df['population'] = df['population'] / 1e6

    # Interpolate missing years linearly
    for col in WB_INDICATORS.keys():
        df[col] = df[col].interpolate(method='linear', limit_direction='both')

    # Drop any remaining unfillable years
    df = df.dropna(subset=['political_stability', 'gdp_per_capita', 'inflation', 'unemployment'])

    if df.empty:
        return 0, f"Insufficient data after interpolation for {country_code}."

    # Update or create CountryYearData records in SQLite
    saved_count = 0
    for _, row in df.iterrows():
        y = int(row['year'])
        stab = round(float(row['political_stability']), 2)
        gdp = round(float(row['gdp_per_capita']), 1)
        inf = round(float(row['inflation']), 1)
        unemp = round(float(row['unemployment']), 1)
        pop = round(float(row['population']), 2) if not np.isnan(row['population']) else 10.0
        popg = round(float(row['population_growth']), 2) if not np.isnan(row['population_growth']) else 0.5

        CountryYearData.objects.update_or_create(
            country=country,
            year=y,
            defaults={
                'political_stability': stab,
                'gdp_per_capita': gdp,
                'inflation': inf,
                'unemployment': unemp,
                'population': pop,
                'population_growth': popg,
            }
        )
        saved_count += 1

    return saved_count, None
