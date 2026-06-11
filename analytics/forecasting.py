"""
analytics/forecasting.py — Time-series demand & revenue forecasting
Uses SARIMA with Holt-Winters as fallback.
"""

import sys
import warnings
from pathlib import Path
from typing import Optional

import pandas as pd
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from analytics.sql_queries import get_monthly_revenue
from config import FORECAST_MONTHS

warnings.filterwarnings("ignore")


def _prepare_series(
    airline: Optional[str] = None,
) -> pd.Series:
    """Load monthly revenue as a time-indexed Series."""
    df = get_monthly_revenue(airline=airline)
    if df.empty:
        return pd.Series(dtype=float)

    df["ds"] = pd.to_datetime(df["year_month"] + "-01")
    df = df.sort_values("ds").set_index("ds")
    series = df["revenue"].asfreq("MS")
    return series


def run_holtwinters(series: pd.Series, periods: int) -> pd.DataFrame:
    """Holt-Winters Exponential Smoothing — always available, no minimum data."""
    from statsmodels.tsa.holtwinters import ExponentialSmoothing

    if len(series) < 4:
        return pd.DataFrame()

    seasonal_periods = 12 if len(series) >= 24 else None
    seasonal         = "add" if seasonal_periods else None

    model = ExponentialSmoothing(
        series,
        trend="add",
        seasonal=seasonal,
        seasonal_periods=seasonal_periods,
        initialization_method="estimated",
    ).fit(optimized=True)

    forecast_idx   = pd.date_range(
        series.index[-1] + pd.offsets.MonthBegin(1),
        periods=periods,
        freq="MS",
    )
    forecast_vals  = model.forecast(periods)
    conf_int_low   = forecast_vals * 0.88
    conf_int_high  = forecast_vals * 1.12

    return pd.DataFrame({
        "ds":        forecast_idx,
        "yhat":      forecast_vals.values,
        "yhat_lower": conf_int_low.values,
        "yhat_upper": conf_int_high.values,
        "model":     "Holt-Winters",
    })


def run_sarima(series: pd.Series, periods: int) -> pd.DataFrame:
    """SARIMA(1,1,1)(1,1,1,12) — requires 24+ months."""
    from statsmodels.tsa.statespace.sarimax import SARIMAX

    model = SARIMAX(
        series,
        order=(1, 1, 1),
        seasonal_order=(1, 1, 1, 12),
        enforce_stationarity=False,
        enforce_invertibility=False,
    ).fit(disp=False)

    forecast_obj  = model.get_forecast(steps=periods)
    forecast_mean = forecast_obj.predicted_mean
    conf_int      = forecast_obj.conf_int(alpha=0.20)

    return pd.DataFrame({
        "ds":         forecast_mean.index,
        "yhat":       forecast_mean.values,
        "yhat_lower": conf_int.iloc[:, 0].values,
        "yhat_upper": conf_int.iloc[:, 1].values,
        "model":      "SARIMA",
    })


def forecast_revenue(
    airline: Optional[str] = None,
    periods: int = FORECAST_MONTHS,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Returns (historical_df, forecast_df).
    Tries SARIMA first; falls back to Holt-Winters.
    """
    series = _prepare_series(airline)
    if series.empty:
        return pd.DataFrame(), pd.DataFrame()

    historical = pd.DataFrame({
        "ds":    series.index,
        "y":     series.values,
        "model": "Actual",
    })

    forecast = pd.DataFrame()
    if len(series) >= 24:
        try:
            forecast = run_sarima(series, periods)
        except Exception:
            pass

    if forecast.empty:
        forecast = run_holtwinters(series, periods)

    return historical, forecast


def seasonal_decomposition(
    airline: Optional[str] = None,
) -> Optional[object]:
    """Run STL decomposition and return statsmodels result object."""
    from statsmodels.tsa.seasonal import seasonal_decompose

    series = _prepare_series(airline)
    if len(series) < 24:
        return None

    try:
        result = seasonal_decompose(series, model="additive", period=12, extrapolate_trend="freq")
        return result
    except Exception:
        return None
