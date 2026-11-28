#!/usr/bin/env bash
# Exit on error
set -o errexit

# Upgrade pip and install all project dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Collect static files with whitenoise
python manage.py collectstatic --no-input

# Run database migrations
python manage.py migrate

# Seed initial demo indicators and country datasets
python manage.py seed_demo_data

# Train and cache scikit-learn models (Random Forest and Linear Regression)
python manage.py train_models
