"""
Predictor service for PoliScope.
Executes stability score forecasts using real trained Scikit-Learn models
(Random Forest, Gradient Boosting, and Linear Regression) with support for
scenario what-if shocks, multi-step auto-regressive trajectory forecasting,
and empirical tree-variance confidence intervals.
"""

import math
import numpy as np
import pandas as pd
from .ml_engine import load_model, get_model_metrics, FEATURES


def calculate_heuristic_fallback(inflation, unemployment, gdp_per_capita):
    """
    Fallback mathematical sensitivity equation if machine learning model is unavailable.
    Baseline reference: 4.0% inflation, 6.0% unemployment, 10,000 USD GDP.
    """
    safe_gdp = max(gdp_per_capita, 100.0)
    return (
        -0.012 * (inflation - 4.0)
        - 0.008 * (unemployment - 6.0)
        + 0.12 * math.log10(safe_gdp / 10000.0)
    )


def compute_prediction_interval(model, x_input, base_score, delta_pred, model_name='Random Forest', horizon=1, confidence_level=90):
    """
    Computes an empirical prediction confidence interval for a forecast.
    For Random Forest: calculates empirical percentiles across all constituent decision
    trees (rf_model.estimators_), capturing tree disagreement / variance.
    For Gradient Boosting and Linear Regression: calculates parametric prediction intervals
    using out-of-sample test RMSE scaled by the multi-step horizon factor sqrt(h).
    """
    ci_lower = None
    ci_upper = None
    std_dev = None

    h_factor = math.sqrt(max(1, horizon))

    # Tree-variance interval for Random Forest
    if model_name == 'Random Forest' and hasattr(model, 'estimators_'):
        try:
            x_vals = x_input.values if hasattr(x_input, 'values') else x_input
            tree_deltas = np.array([tree.predict(x_vals)[0] for tree in model.estimators_])
            std_dev = float(np.std(tree_deltas))

            p_low = 5.0 if confidence_level == 90 else 2.5
            p_high = 95.0 if confidence_level == 90 else 97.5

            # Distance of percentiles from mean delta, scaled by multi-step horizon factor
            low_diff = (float(np.percentile(tree_deltas, p_low)) - delta_pred) * h_factor
            high_diff = (float(np.percentile(tree_deltas, p_high)) - delta_pred) * h_factor

            projected = base_score + (delta_pred * h_factor)
            ci_lower = projected + low_diff
            ci_upper = projected + high_diff
        except Exception:
            pass

    if ci_lower is None or ci_upper is None:
        # Parametric fallback using model RMSE
        metrics = get_model_metrics() or {}
        norm_key = 'random_forest' if 'forest' in model_name.lower() else (
            'gradient_boosting' if 'boost' in model_name.lower() else 'linear_regression'
        )
        rmse = float(metrics.get(norm_key, {}).get('rmse', 0.075))
        z = 1.645 if confidence_level == 90 else 1.96
        margin = z * rmse * h_factor
        projected = base_score + (delta_pred * h_factor)
        ci_lower = projected - margin
        ci_upper = projected + margin
        std_dev = rmse

    # Clamp bounds strictly to official WGI bounds [-2.5, +2.5]
    ci_lower = max(-2.5, min(2.5, round(ci_lower, 2)))
    ci_upper = max(-2.5, min(2.5, round(ci_upper, 2)))
    if ci_lower > ci_upper:
        ci_lower, ci_upper = ci_upper, ci_lower

    return {
        'lower': ci_lower,
        'upper': ci_upper,
        'margin': round((ci_upper - ci_lower) / 2.0, 2),
        'std_dev': round(float(std_dev or 0.05), 3),
        'confidence_level': confidence_level,
    }


def predict_trajectory(latest_record, steps=3, model_name='Random Forest', shock_offsets=None):
    """
    Computes a recursive multi-step auto-regressive forecast for t+1, t+2, t+3...
    In year 1, predicts stability S_1 from baseline S_0 and user scenario shocks.
    In year 2, S_1 becomes the lagged stability input, macro shocks persist with realistic decay (80%),
    and the model predicts S_2.
    In year 3, S_2 becomes the lagged input, and the model predicts S_3.
    Returns point predictions, confidence interval bounds, and risk classifications for each horizon.
    """
    if shock_offsets is None:
        shock_offsets = {}

    inf_shift = float(shock_offsets.get('inflation', shock_offsets.get('inf', 0.0)))
    unemp_shift = float(shock_offsets.get('unemployment', shock_offsets.get('unemp', 0.0)))
    gdp_pct_shift = float(shock_offsets.get('gdp', shock_offsets.get('gdp_pct', 0.0)))

    base_year = int(latest_record.year)
    base_stab = float(latest_record.political_stability)
    base_inf = float(latest_record.inflation)
    base_unemp = float(latest_record.unemployment)
    base_gdp = float(latest_record.gdp_per_capita)
    base_pop_growth = float(latest_record.population_growth)

    model = load_model(model_name)

    trajectory = []
    current_stab = base_stab

    for step in range(1, steps + 1):
        target_year = base_year + step

        # Shock persistence / decay across years (100% in y1, 80% in y2, 65% in y3)
        decay = 1.0 if step == 1 else (0.80 if step == 2 else 0.65)
        eff_inf = base_inf + (inf_shift * decay)
        eff_unemp = max(0.0, base_unemp + (unemp_shift * decay))

        # GDP compounding: base GDP * shock * (1 + 2% standard annual trend growth)
        trend_growth = (1.02) ** (step - 1)
        eff_gdp = max(100.0, (base_gdp * (1.0 + (gdp_pct_shift * decay) / 100.0)) * trend_growth)
        eff_log_gdp = math.log10(eff_gdp)
        eff_pop_growth = base_pop_growth

        x_input = pd.DataFrame([[
            current_stab,
            eff_inf,
            eff_unemp,
            eff_log_gdp,
            eff_pop_growth
        ]], columns=FEATURES)

        if model is not None:
            try:
                annual_delta = float(model.predict(x_input)[0])
            except Exception:
                annual_delta = calculate_heuristic_fallback(eff_inf, eff_unemp, eff_gdp) * 0.35
        else:
            annual_delta = calculate_heuristic_fallback(eff_inf, eff_unemp, eff_gdp) * 0.35

        # Projected score for this step
        next_stab = max(-2.5, min(2.5, round(current_stab + annual_delta, 2)))

        # Calculate empirical confidence interval for this step
        ci = compute_prediction_interval(
            model=model,
            x_input=x_input,
            base_score=current_stab,
            delta_pred=annual_delta,
            model_name=model_name,
            horizon=step,
            confidence_level=90
        )

        # Risk classification
        if next_stab < -0.75:
            r_label, r_class = 'High Risk', 'bad'
        elif next_stab >= 0.25:
            r_label, r_class = 'Low Risk', 'ok'
        else:
            r_label, r_class = 'Moderate Risk', 'wa'

        trajectory.append({
            'step': step,
            'year': target_year,
            'score': next_stab,
            'annual_delta': round(annual_delta, 2),
            'cumulative_delta': round(next_stab - base_stab, 2),
            'ci_lower': ci['lower'],
            'ci_upper': ci['upper'],
            'margin': ci['margin'],
            'std_dev': ci['std_dev'],
            'confidence_level': ci['confidence_level'],
            'risk_label': r_label,
            'risk_class': r_class,
            'macro_inputs': {
                'inflation': round(eff_inf, 2),
                'unemployment': round(eff_unemp, 2),
                'gdp_per_capita': round(eff_gdp, 2)
            }
        })

        # Auto-regressive state update: predicted stability becomes next lag
        current_stab = next_stab

    return trajectory


def predict_stability(latest_record, target_year=2024, model_name='Random Forest', shock_offsets=None):
    """
    Predicts sovereign political stability for a future year.
    Returns:
        float: Clamped political stability score within the World Bank WGI range [-2.5, +2.5].
    """
    year_gap = max(1, int(target_year) - int(latest_record.year))
    traj = predict_trajectory(
        latest_record=latest_record,
        steps=year_gap,
        model_name=model_name,
        shock_offsets=shock_offsets
    )
    return traj[-1]['score'] if traj else float(latest_record.political_stability)


def predict_stability_detailed(latest_record, target_year=2024, model_name='Random Forest', shock_offsets=None):
    """
    Runs prediction and returns a rich dictionary containing the projected score,
    delta vs baseline, applied shocks, confidence interval bounds, 3-year auto-regressive trajectory,
    and model evaluation metrics.
    """
    if shock_offsets is None:
        shock_offsets = {}

    year_gap = max(1, int(target_year) - int(latest_record.year))
    steps_to_run = max(3, year_gap)

    # Compute trajectory for at least 3 years (or horizon)
    traj = predict_trajectory(
        latest_record=latest_record,
        steps=steps_to_run,
        model_name=model_name,
        shock_offsets=shock_offsets
    )

    # Find the target step matching target_year
    target_item = next((item for item in traj if item['year'] == int(target_year)), traj[min(year_gap - 1, len(traj) - 1)])

    predicted_score = target_item['score']
    base_score = round(float(latest_record.political_stability), 2)
    delta = round(predicted_score - base_score, 2)

    metrics = get_model_metrics() or {}
    norm_key = 'random_forest' if 'forest' in model_name.lower() else (
        'gradient_boosting' if 'boost' in model_name.lower() else 'linear_regression'
    )
    model_eval = metrics.get(norm_key, {})

    return {
        'code': latest_record.country_id,
        'country_name': latest_record.country.name,
        'flag': latest_record.country.flag,
        'baseline_year': latest_record.year,
        'baseline_score': base_score,
        'target_year': target_year,
        'model_used': model_name,
        'predicted_score': predicted_score,
        'delta': delta,
        'risk_label': target_item['risk_label'],
        'risk_class': target_item['risk_class'],
        'confidence_interval': {
            'lower': target_item['ci_lower'],
            'upper': target_item['ci_upper'],
            'margin': target_item['margin'],
            'std_dev': target_item['std_dev'],
            'confidence_level': target_item['confidence_level'],
        },
        'trajectory': traj[:3],  # 3-year multi-step trajectory
        'shocks_applied': shock_offsets,
        'model_metrics': model_eval,
    }
