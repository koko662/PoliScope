"""
Data cleaning and ingestion pipeline for PoliScope.
Handles format detection (Tidy Long vs World Bank Wide), missing value interpolation,
macroeconomic outlier boundaries, and database synchronization.
"""

import logging
import numpy as np
import pandas as pd

logger = logging.getLogger(__name__)

# Standard column aliases mapped to our canonical model field names
COLUMN_ALIASES = {
    'country_code': 'country_code',
    'country': 'country_code',
    'code': 'country_code',
    'iso3': 'country_code',
    'iso': 'country_code',
    'country_name': 'country_name',
    'name': 'country_name',
    'year': 'year',
    'date': 'year',
    'political_stability': 'political_stability',
    'stability': 'political_stability',
    'stab': 'political_stability',
    'wgi': 'political_stability',
    'gdp_per_capita': 'gdp_per_capita',
    'gdp': 'gdp_per_capita',
    'gdp_pc': 'gdp_per_capita',
    'inflation': 'inflation',
    'inf': 'inflation',
    'cpi': 'inflation',
    'unemployment': 'unemployment',
    'unemp': 'unemployment',
    'unemployment_rate': 'unemployment',
    'population': 'population',
    'pop': 'population',
    'population_growth': 'population_growth',
    'pop_growth': 'population_growth',
}


def normalize_column_name(col):
    """
    Strips whitespace and converts common variations into our internal canonical names.
    """
    clean = str(col).strip().lower().replace(' ', '_').replace('-', '_')
    return COLUMN_ALIASES.get(clean, clean)


def detect_country_from_filename(filename):
    """
    Infers the sovereign country code and name from the filename.
    Matches against ISO 3-letter codes and common English sovereign names.
    E.g. 'nepal_political_stability_1996_2024.csv' -> ('NPL', 'Nepal')
         'india.csv' -> ('IND', 'India')
         'usa_series.csv' -> ('USA', 'United States')
    """
    if not filename:
        return None, None
    try:
        from core.models import Country
        name_clean = str(filename).lower().replace('-', '_').replace(' ', '_').replace('.', '_')
        tokens = [t for t in name_clean.split('_') if t]

        # 1. Exact token match for 3-letter codes
        for c in Country.objects.all():
            if c.code.lower() in tokens:
                return c.code, c.name

        # 2. Substring match for country names
        for c in Country.objects.all():
            c_slug = c.name.lower().replace(' ', '_')
            if c_slug in name_clean:
                return c.code, c.name
    except Exception:
        pass
    return None, None


def parse_and_clean_csv(file_obj, save_to_db=False, target_country=None):
    """
    Parses an uploaded CSV file, standardizes columns, imputes missing values,
    infers the target country from filename if omitted, and optionally ingests
    the cleaned rows into the Django database.

    Returns:
        tuple: (cleaned_df, error_message, summary_dict)
    """
    try:
        # Support both file paths and uploaded file streams
        if hasattr(file_obj, 'seek'):
            file_obj.seek(0)
        df = pd.read_csv(file_obj)
    except Exception as e:
        return None, f"Failed to read CSV file: {str(e)}", {}

    if df.empty:
        return None, "The uploaded CSV file is empty.", {}

    # Replace common international missing markers with NaN
    df.replace(['..', 'NA', 'n/a', 'N/A', 'null', 'NULL', '', ' '], np.nan, inplace=True)

    import re

    # Clean column headers
    df.columns = [normalize_column_name(c) for c in df.columns]

    # Check if wide format (contains 4-digit year columns like 1996, 1997 or 1996_[yr1996]...)
    year_cols = [c for c in df.columns if re.match(r'^(19|20)\d\d', str(c).strip())]

    if year_cols and ('country_code' in df.columns or 'country_name' in df.columns):
        # Reshape World Bank wide format into tidy long format
        id_vars = [c for c in df.columns if c not in year_cols]
        df = pd.melt(df, id_vars=id_vars, value_vars=year_cols, var_name='year_raw', value_name='value')
        extracted_year = df['year_raw'].astype(str).str.extract(r'(\d{4})')[0]
        df['year'] = pd.to_numeric(extracted_year, errors='coerce')

        # Detect indicator from series name or series code
        series_cols = [c for c in df.columns if 'series' in c.lower()]
        target_field = 'political_stability'
        if series_cols:
            series_val = str(df[series_cols[0]].dropna().iloc[0] if not df[series_cols[0]].dropna().empty else '').lower()
            if any(term in series_val for term in ['gdp', 'pcap', 'capita']):
                target_field = 'gdp_per_capita'
            elif any(term in series_val for term in ['inflation', 'cpi']):
                target_field = 'inflation'
            elif any(term in series_val for term in ['unemployment', 'unemploy']):
                target_field = 'unemployment'
            elif any(term in series_val for term in ['population', 'pop']):
                target_field = 'population'

        df[target_field] = pd.to_numeric(df['value'], errors='coerce')

    # If country_code column is missing, attempt to infer from target_country or filename
    filename = getattr(file_obj, 'name', '')
    if 'country_code' not in df.columns:
        inferred_code = None
        inferred_name = None

        if target_country and target_country.lower() != 'auto':
            try:
                from core.models import Country
                c_obj = Country.objects.filter(code=target_country.strip().upper()).first()
                if c_obj:
                    inferred_code = c_obj.code
                    inferred_name = c_obj.name
            except Exception:
                pass

        if not inferred_code:
            inferred_code, inferred_name = detect_country_from_filename(filename)

        if inferred_code:
            df['country_code'] = inferred_code
            if 'country_name' not in df.columns:
                df['country_name'] = inferred_name

    # Ensure required minimum columns exist
    if 'country_code' not in df.columns or 'year' not in df.columns:
        return None, "CSV must contain at least 'country_code' (or 'code') and 'year' columns, or have the country name in the filename.", {}

    # Standardize country codes to uppercase 3-letter strings
    df['country_code'] = df['country_code'].astype(str).str.strip().str.upper()

    # Convert year to integer
    df['year'] = pd.to_numeric(df['year'], errors='coerce')
    df = df.dropna(subset=['country_code', 'year'])
    df['year'] = df['year'].astype(int)

    # Numeric indicator columns to convert and clean
    numeric_fields = [
        'political_stability',
        'gdp_per_capita',
        'inflation',
        'unemployment',
        'population',
        'population_growth'
    ]

    for field in numeric_fields:
        if field in df.columns:
            df[field] = pd.to_numeric(df[field], errors='coerce')

    # Sort sequentially before interpolation
    df.sort_values(by=['country_code', 'year'], inplace=True)

    # Perform smart interpolation for missing years per country
    for field in numeric_fields:
        if field in df.columns:
            # Linear interpolation for middle gaps, forward/backward fill for edges
            df[field] = df.groupby('country_code')[field].transform(
                lambda s: s.interpolate(method='linear', limit_direction='both')
            )

    # Outlier winsorization and physical boundaries
    if 'political_stability' in df.columns:
        df['political_stability'] = df['political_stability'].clip(lower=-2.5, upper=2.5)

    if 'unemployment' in df.columns:
        df['unemployment'] = df['unemployment'].clip(lower=0.0, upper=100.0)

    if 'gdp_per_capita' in df.columns:
        df['gdp_per_capita'] = df['gdp_per_capita'].clip(lower=50.0)

    if 'inflation' in df.columns:
        # Winsorize extreme hyperinflation spikes above 500%
        df['inflation'] = df['inflation'].clip(lower=-50.0, upper=500.0)

    detected_codes = list(df['country_code'].unique())
    if len(detected_codes) == 1:
        c_code = detected_codes[0]
        try:
            from core.models import Country
            c_obj = Country.objects.filter(code=c_code).first()
            detected_label = f"{c_obj.flag} {c_obj.name} ({c_code})" if c_obj else c_code
        except Exception:
            detected_label = c_code
    else:
        detected_label = f"{len(detected_codes)} Sovereign Nations"

    summary = {
        'total_rows': int(len(df)),
        'countries_found': int(df['country_code'].nunique()),
        'detected_country': detected_label,
        'year_range': f"{int(df['year'].min())} - {int(df['year'].max())}" if not df.empty else "N/A",
        'records_created': 0,
        'records_updated': 0,
    }

    # Optionally persist the cleaned observations into the database
    if save_to_db:
        from core.models import Country, CountryYearData

        for _, row in df.iterrows():
            code = row['country_code']
            year = int(row['year'])

            # Ensure country exists
            country, _ = Country.objects.get_or_create(
                code=code,
                defaults={
                    'name': row.get('country_name') or code,
                    'flag': '🌐',
                    'region': 'Other'
                }
            )

            # Build defaults payload
            defaults = {}
            if 'political_stability' in row and not pd.isna(row['political_stability']):
                defaults['political_stability'] = float(row['political_stability'])
            if 'gdp_per_capita' in row and not pd.isna(row['gdp_per_capita']):
                defaults['gdp_per_capita'] = float(row['gdp_per_capita'])
            if 'inflation' in row and not pd.isna(row['inflation']):
                defaults['inflation'] = float(row['inflation'])
            if 'unemployment' in row and not pd.isna(row['unemployment']):
                defaults['unemployment'] = float(row['unemployment'])
            if 'population' in row and not pd.isna(row['population']):
                defaults['population'] = float(row['population'])
            if 'population_growth' in row and not pd.isna(row['population_growth']):
                defaults['population_growth'] = float(row['population_growth'])

            # Set sensible defaults for any missing non-nullable model fields
            defaults.setdefault('political_stability', 0.0)
            defaults.setdefault('gdp_per_capita', 1000.0)
            defaults.setdefault('inflation', 3.0)
            defaults.setdefault('unemployment', 5.0)
            defaults.setdefault('population', 1.0)
            defaults.setdefault('population_growth', 0.0)

            _, created = CountryYearData.objects.update_or_create(
                country=country,
                year=year,
                defaults=defaults
            )
            if created:
                summary['records_created'] += 1
            else:
                summary['records_updated'] += 1

    return df, None, summary
