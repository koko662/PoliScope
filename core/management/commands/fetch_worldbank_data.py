"""
Django management command to harvest real macroeconomic data from the World Bank API.

Usage:
    python manage.py fetch_worldbank_data --country=NPL
    python manage.py fetch_worldbank_data --all
    python manage.py fetch_worldbank_data --sync-currencies --seed-crises
"""

from django.core.management.base import BaseCommand
from core.models import Country
from core.services.worldbank_service import (
    ingest_country_from_worldbank,
    sync_country_currency_metadata,
    seed_crisis_events
)
from core.services.ml_engine import train_and_save_models


class Command(BaseCommand):
    help = 'Harvests official macroeconomic and WGI stability data directly from the World Bank API.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--country',
            type=str,
            help='ISO-3 country code to harvest (e.g. NPL, USA, IND).'
        )
        parser.add_argument(
            '--all',
            action='store_true',
            help='Harvest World Bank data for all registered countries.'
        )
        parser.add_argument(
            '--sync-currencies',
            action='store_true',
            default=True,
            help='Sync localized currency symbols and USD exchange rates.'
        )
        parser.add_argument(
            '--seed-crises',
            action='store_true',
            default=True,
            help='Populate curated historical crisis milestones for timeline charts.'
        )
        parser.add_argument(
            '--retrain',
            action='store_true',
            default=True,
            help='Automatically retrain Random Forest models after data ingestion.'
        )

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Starting PoliScope World Bank Data Harvester..."))

        # 1. Sync Currency Metadata
        if options.get('sync_currencies'):
            n_curr = sync_country_currency_metadata()
            self.stdout.write(self.style.SUCCESS(f"[OK] Synchronized currency metadata for {n_curr} countries."))

        # 2. Seed Crisis Events
        if options.get('seed_crises'):
            n_crisis = seed_crisis_events(options.get('country'))
            self.stdout.write(self.style.SUCCESS(f"[OK] Seeded {n_crisis} historical crisis milestone events."))

        # 3. Determine target countries
        country_code = options.get('country')
        if country_code:
            targets = [country_code.upper()]
        elif options.get('all'):
            targets = list(Country.objects.values_list('code', flat=True))
        else:
            self.stdout.write(self.style.WARNING("No country specified. Use --country=NPL or --all. Harvester finished."))
            return

        total_records = 0
        for code in targets:
            self.stdout.write(f"Fetching official World Bank series for '{code}'...")
            n_saved, err = ingest_country_from_worldbank(code)
            if err:
                self.stdout.write(self.style.WARNING(f"  [WARN] {err}"))
            else:
                self.stdout.write(self.style.SUCCESS(f"  [OK] {code}: {n_saved} annual observations ingested from World Bank."))
                total_records += n_saved

        self.stdout.write(self.style.SUCCESS(f"\nTotal observations updated: {total_records}"))

        # 4. Retrain Models
        if options.get('retrain') and total_records > 0:
            self.stdout.write(self.style.NOTICE("Retraining Scikit-Learn models with newly ingested data..."))
            metrics = train_and_save_models()
            if metrics:
                self.stdout.write(self.style.SUCCESS(
                    f"[OK] Random Forest retrained: R2={metrics['random_forest']['r2_score']}, "
                    f"RMSE={metrics['random_forest']['rmse']}"
                ))
