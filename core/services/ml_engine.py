"""
Machine Learning Engine for PoliScope.
Handles dataset preparation, train/test splitting, Scikit-Learn model training,
out-of-sample evaluation, and model serialization using joblib.
"""

import os
import json
import logging
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

logger = logging.getLogger(__name__)

# Directory where trained ML models and metrics are saved
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_DIR = os.path.join(BASE_DIR, 'ml_models')
RF_MODEL_PATH = os.path.join(MODELS_DIR, 'random_forest.joblib')
GB_MODEL_PATH = os.path.join(MODELS_DIR, 'gradient_boosting.joblib')
LR_MODEL_PATH = os.path.join(MODELS_DIR, 'linear_regression.joblib')
METRICS_PATH = os.path.join(MODELS_DIR, 'metrics.json')

# Standard feature columns used for prediction
FEATURES = ['stab_lag1', 'inf', 'unemp', 'log_gdp', 'pop_growth']

# In-memory cache for loaded models
_MODEL_CACHE = {}


def prepare_training_dataframe():
    """
    Extracts all country time-series from the database and constructs
    the feature matrix including 1-year lagged political stability and log GDP.
    """
    from core.models import CountryYearData

    records = CountryYearData.objects.select_related('country').order_by('country_id', 'year')
    data = []
    for r in records:
        data.append({
            'country': r.country_id,
            'year': r.year,
            'stab': float(r.political_stability),
            'gdp': float(r.gdp_per_capita),
            'inf': float(r.inflation),
            'unemp': float(r.unemployment),
            'pop_growth': float(r.population_growth),
        })

    if not data:
        return None

    df = pd.DataFrame(data)

    # Calculate 1-year lag of political stability per country
    df['stab_lag1'] = df.groupby('country')['stab'].shift(1)

    # Target: annual change in stability (delta)
    df['stab_diff'] = df['stab'] - df['stab_lag1']

    # Scale GDP logarithmically to prevent extreme wealth distortion
    df['log_gdp'] = np.log10(np.maximum(df['gdp'], 100.0))

    # Drop the first observation of each country because it has no lag
    df = df.dropna().reset_index(drop=True)
    return df


def train_and_save_models():
    """
    Trains Random Forest and Linear Regression models on historical data before 2018.
    Evaluates out-of-sample performance on 2018-2023.
    Saves the trained models and metrics to disk.
    """
    os.makedirs(MODELS_DIR, exist_ok=True)

    df = prepare_training_dataframe()
    if df is None or len(df) < 50:
        logger.warning("Not enough data to train models. Using fallback defaults.")
        return None

    # Dynamic temporal split based on actual data years
    min_year = int(df['year'].min())
    max_year = int(df['year'].max())
    split_year = max(min_year + 5, max_year - 5) if (max_year - min_year >= 8) else int(min_year + (max_year - min_year) * 0.75)
    train = df[df['year'] < split_year]
    test = df[df['year'] >= split_year]

    train_period = f"{min_year}-{split_year - 1}"
    test_period = f"{split_year}-{max_year}"

    if len(train) == 0 or len(test) == 0:
        # Fallback to 80/20 random split if years are missing
        train = df.sample(frac=0.8, random_state=42)
        test = df.drop(train.index)
        train_period = f"Random 80% ({min_year}-{max_year})"
        test_period = f"Random 20% ({min_year}-{max_year})"

    X_train, y_train_diff = train[FEATURES], train['stab_diff']
    X_test, y_test_diff = test[FEATURES], test['stab_diff']

    # 1. Train Random Forest Regressor
    rf_model = RandomForestRegressor(
        n_estimators=100,
        max_depth=5,
        min_samples_split=4,
        random_state=42
    )
    rf_model.fit(X_train, y_train_diff)

    # 2. Train Gradient Boosting Regressor
    gb_model = GradientBoostingRegressor(
        n_estimators=100,
        learning_rate=0.08,
        max_depth=3,
        random_state=42
    )
    gb_model.fit(X_train, y_train_diff)

    # 3. Train Linear Regression baseline
    lr_model = LinearRegression()
    lr_model.fit(X_train, y_train_diff)

    # Out-of-sample evaluation: reconstruct predicted stability = lag1 + predicted_diff
    rf_pred_diff = rf_model.predict(X_test)
    rf_pred_stab = np.clip(test['stab_lag1'] + rf_pred_diff, -2.5, 2.5)

    gb_pred_diff = gb_model.predict(X_test)
    gb_pred_stab = np.clip(test['stab_lag1'] + gb_pred_diff, -2.5, 2.5)

    lr_pred_diff = lr_model.predict(X_test)
    lr_pred_stab = np.clip(test['stab_lag1'] + lr_pred_diff, -2.5, 2.5)

    y_true_stab = test['stab']

    # Sample out-of-sample points for the scatter plot: [actual, predicted]
    rf_points = [
        [round(float(act), 3), round(float(pred), 3)]
        for act, pred in zip(y_true_stab, rf_pred_stab)
    ]
    gb_points = [
        [round(float(act), 3), round(float(pred), 3)]
        for act, pred in zip(y_true_stab, gb_pred_stab)
    ]
    lr_points = [
        [round(float(act), 3), round(float(pred), 3)]
        for act, pred in zip(y_true_stab, lr_pred_stab)
    ]

    # Compute evaluation metrics
    metrics = {
        'training_samples': int(len(train)),
        'test_samples': int(len(test)),
        'train_period': train_period,
        'test_period': test_period,
        'features': FEATURES,
        'random_forest': {
            'r2_score': round(float(r2_score(y_true_stab, rf_pred_stab)), 4),
            'mae': round(float(mean_absolute_error(y_true_stab, rf_pred_stab)), 4),
            'rmse': round(float(np.sqrt(mean_squared_error(y_true_stab, rf_pred_stab))), 4),
            'feature_importances': {
                feat: round(float(imp), 4)
                for feat, imp in zip(FEATURES, rf_model.feature_importances_)
            },
            'test_points': rf_points,
        },
        'gradient_boosting': {
            'r2_score': round(float(r2_score(y_true_stab, gb_pred_stab)), 4),
            'mae': round(float(mean_absolute_error(y_true_stab, gb_pred_stab)), 4),
            'rmse': round(float(np.sqrt(mean_squared_error(y_true_stab, gb_pred_stab))), 4),
            'feature_importances': {
                feat: round(float(imp), 4)
                for feat, imp in zip(FEATURES, gb_model.feature_importances_)
            },
            'test_points': gb_points,
        },
        'linear_regression': {
            'r2_score': round(float(r2_score(y_true_stab, lr_pred_stab)), 4),
            'mae': round(float(mean_absolute_error(y_true_stab, lr_pred_stab)), 4),
            'rmse': round(float(np.sqrt(mean_squared_error(y_true_stab, lr_pred_stab))), 4),
            'coefficients': {
                feat: round(float(coef), 4)
                for feat, coef in zip(FEATURES, lr_model.coef_)
            },
            'test_points': lr_points,
        }
    }

    # Save trained models to disk
    joblib.dump(rf_model, RF_MODEL_PATH)
    joblib.dump(gb_model, GB_MODEL_PATH)
    joblib.dump(lr_model, LR_MODEL_PATH)

    with open(METRICS_PATH, 'w', encoding='utf-8') as f:
        json.dump(metrics, f, indent=2)

    # Update memory cache
    _MODEL_CACHE['Random Forest'] = rf_model
    _MODEL_CACHE['Gradient Boosting'] = gb_model
    _MODEL_CACHE['Linear Regression'] = lr_model
    _MODEL_CACHE['metrics'] = metrics

    logger.info("Successfully trained and saved PoliScope ML models.")
    return metrics


def load_model(model_name='Random Forest'):
    """
    Loads a trained Scikit-Learn model from disk or cache.
    Automatically triggers model training if files do not exist yet.
    """
    global _MODEL_CACHE

    norm_name = str(model_name).strip().lower().replace('_', ' ')
    if 'gradient' in norm_name or 'boost' in norm_name:
        canonical_name = 'Gradient Boosting'
        model_path = GB_MODEL_PATH
    elif 'linear' in norm_name or 'lr' in norm_name:
        canonical_name = 'Linear Regression'
        model_path = LR_MODEL_PATH
    else:
        canonical_name = 'Random Forest'
        model_path = RF_MODEL_PATH

    if canonical_name in _MODEL_CACHE:
        return _MODEL_CACHE[canonical_name]

    # If models do not exist on disk, train them now
    if not os.path.exists(model_path):
        train_and_save_models()

    try:
        if os.path.exists(model_path):
            model = joblib.load(model_path)
            _MODEL_CACHE[canonical_name] = model
            return model
    except Exception as e:
        logger.error(f"Error loading model '{canonical_name}': {e}")

    return None


def get_model_metrics():
    """
    Returns the out-of-sample evaluation metrics for trained models.
    """
    global _MODEL_CACHE
    if 'metrics' in _MODEL_CACHE:
        return _MODEL_CACHE['metrics']

    if os.path.exists(METRICS_PATH):
        try:
            with open(METRICS_PATH, 'r', encoding='utf-8') as f:
                metrics = json.load(f)
                _MODEL_CACHE['metrics'] = metrics
                return metrics
        except Exception:
            pass

    return train_and_save_models()
