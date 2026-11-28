"""
Django management command to train PoliScope machine learning models.
Usage:
    python manage.py train_models
"""

from django.core.management.base import BaseCommand
from core.services.ml_engine import train_and_save_models


class Command(BaseCommand):
    help = 'Trains Random Forest and Linear Regression models on historical data and saves them.'

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Training PoliScope machine learning models..."))

        metrics = train_and_save_models()

        if not metrics:
            self.stdout.write(self.style.ERROR("Failed to train models: not enough data."))
            return

        self.stdout.write(self.style.SUCCESS("\nModel Training & Out-of-Sample Evaluation Complete!"))
        self.stdout.write(f"Training Samples: {metrics['training_samples']} ({metrics.get('train_period', 'Historical')})")
        self.stdout.write(f"Test Samples: {metrics['test_samples']} ({metrics.get('test_period', 'Out-of-sample')})\n")

        rf = metrics['random_forest']
        self.stdout.write(self.style.MIGRATE_HEADING("1. Random Forest Regressor:"))
        self.stdout.write(f"   R2 Score: {rf['r2_score']}")
        self.stdout.write(f"   MAE:      {rf['mae']}")
        self.stdout.write(f"   RMSE:     {rf['rmse']}")
        self.stdout.write("   Feature Importances:")
        for feat, imp in rf['feature_importances'].items():
            self.stdout.write(f"     - {feat}: {imp}")

        gb = metrics.get('gradient_boosting', {})
        if gb:
            self.stdout.write(self.style.MIGRATE_HEADING("\n2. Gradient Boosting Regressor:"))
            self.stdout.write(f"   R2 Score: {gb.get('r2_score')}")
            self.stdout.write(f"   MAE:      {gb.get('mae')}")
            self.stdout.write(f"   RMSE:     {gb.get('rmse')}")
            self.stdout.write("   Feature Importances:")
            for feat, imp in gb.get('feature_importances', {}).items():
                self.stdout.write(f"     - {feat}: {imp}")

        lr = metrics['linear_regression']
        self.stdout.write(self.style.MIGRATE_HEADING("\n3. Linear Regression Baseline:"))
        self.stdout.write(f"   R2 Score: {lr['r2_score']}")
        self.stdout.write(f"   MAE:      {lr['mae']}")
        self.stdout.write(f"   RMSE:     {lr['rmse']}")
