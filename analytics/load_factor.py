"""
analytics/load_factor.py — Occupancy and seat utilisation analytics
"""

import sys
from pathlib import Path
from typing import Optional

import pandas as pd
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from analytics.sql_queries import get_load_factor_heatmap, get_load_factor_by_class, get_monthly_revenue


def get_occupancy_summary(
    year_month_start: str = "2023-01",
    year_month_end:   str = "2024-12",
    airline: Optional[str] = None,
) -> dict:
    df = get_monthly_revenue(airline=airline)
    if df.empty:
        return {}
    mask = (df["year_month"] >= year_month_start) & (df["year_month"] <= year_month_end)
    df   = df[mask]
    avg_lf = df["avg_load_factor"].mean() if not df.empty else 0
    max_lf = df["avg_load_factor"].max() if not df.empty else 0
    min_lf = df["avg_load_factor"].min() if not df.empty else 0
    return {
        "avg_load_factor": round(avg_lf, 4),
        "max_load_factor": round(max_lf, 4),
        "min_load_factor": round(min_lf, 4),
    }


def get_heatmap_pivot(
    year_month_start: str = "2023-01",
    year_month_end:   str = "2024-12",
    airline: Optional[str] = None,
    top_n_routes: int = 20,
) -> pd.DataFrame:
    """Return a pivot table (routes × months) of avg load factor — for heatmap."""
    df = get_load_factor_heatmap(year_month_start, year_month_end, airline)
    if df.empty:
        return pd.DataFrame()

    # Keep only top N routes by avg load factor
    top_routes = (
        df.groupby("route")["load_factor"]
        .mean()
        .nlargest(top_n_routes)
        .index.tolist()
    )
    df = df[df["route"].isin(top_routes)]
    pivot = df.pivot_table(index="route", columns="year_month", values="load_factor")
    return pivot


def get_peak_vs_offpeak(
    year_month_start: str = "2023-01",
    year_month_end:   str = "2024-12",
    airline: Optional[str] = None,
) -> pd.DataFrame:
    """Classify months as Peak (Jun-Aug, Dec) vs Off-Peak and compare load factors."""
    df = get_monthly_revenue(airline=airline)
    if df.empty:
        return pd.DataFrame()

    mask = (df["year_month"] >= year_month_start) & (df["year_month"] <= year_month_end)
    df = df[mask].copy()
    df["month_num"] = df["year_month"].str[5:].astype(int)
    df["season"] = df["month_num"].apply(
        lambda m: "Peak" if m in [6, 7, 8, 12] else "Off-Peak"
    )
    return df.groupby("season").agg(
        avg_load_factor=("avg_load_factor", "mean"),
        avg_revenue=("revenue", "mean"),
        months=("year_month", "count"),
    ).reset_index()


def get_utilisation_by_class(
    year_month_start: str = "2023-01",
    year_month_end:   str = "2024-12",
) -> pd.DataFrame:
    df = get_load_factor_by_class(year_month_start, year_month_end)
    if df.empty:
        return pd.DataFrame()
    df["month_num"] = df["year_month"].str[5:].astype(int)
    return df.sort_values(["year_month", "booking_class"])
