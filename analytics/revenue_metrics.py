"""
analytics/revenue_metrics.py — RPK, Yield, PRASK calculations
"""

import sys
from pathlib import Path
from typing import Optional

import pandas as pd
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from analytics.sql_queries import get_kpi_summary, get_monthly_revenue, get_revenue_by_class


def get_revenue_kpis(
    year_month_start: str = "2023-01",
    year_month_end:   str = "2024-12",
    airline: Optional[str] = None,
) -> dict:
    """Return a dict of headline KPIs for the dashboard cards."""
    df = get_kpi_summary(year_month_start, year_month_end, airline)
    if df.empty:
        return {}

    row = df.iloc[0]
    return {
        "total_revenue":     round(float(row.get("total_revenue", 0) or 0), 2),
        "total_bookings":    int(row.get("total_bookings", 0) or 0),
        "avg_load_factor":   round(float(row.get("avg_load_factor", 0) or 0), 4),
        "total_rpk":         round(float(row.get("total_rpk", 0) or 0), 0),
        "total_ask":         round(float(row.get("total_ask", 0) or 0), 0),
        "avg_yield":         round(float(row.get("avg_yield", 0) or 0), 5),
        "avg_prask":         round(float(row.get("avg_prask", 0) or 0), 5),
        "overall_avg_fare":  round(float(row.get("overall_avg_fare", 0) or 0), 2),
        "active_routes":     int(row.get("active_routes", 0) or 0),
        "active_airlines":   int(row.get("active_airlines", 0) or 0),
    }


def calculate_rpk(df: pd.DataFrame) -> pd.Series:
    """Revenue Passenger Kilometres = pax × distance."""
    return df["booked_seats"] * df["distance_km"]


def calculate_ask(df: pd.DataFrame) -> pd.Series:
    """Available Seat Kilometres = total_seats × distance."""
    return df["total_seats"] * df["distance_km"]


def calculate_yield(revenue: pd.Series, rpk: pd.Series) -> pd.Series:
    """Yield = Revenue / RPK  (USD per RPK)."""
    return revenue / rpk.replace(0, np.nan)


def calculate_prask(revenue: pd.Series, ask: pd.Series) -> pd.Series:
    """PRASK = Passenger Revenue / ASK  (USD per ASK)."""
    return revenue / ask.replace(0, np.nan)


def get_yoy_comparison(
    metric: str = "revenue",
    airline: Optional[str] = None,
) -> pd.DataFrame:
    """Year-over-year comparison for a given metric."""
    df = get_monthly_revenue(airline=airline)
    if df.empty:
        return df

    df["year"]  = df["year_month"].str[:4]
    df["month"] = df["year_month"].str[5:]

    pivot = df.pivot_table(index="month", columns="year", values=metric, aggfunc="sum")
    pivot = pivot.reset_index()
    return pivot


def get_revenue_breakdown(
    year_month_start: str = "2023-01",
    year_month_end:   str = "2024-12",
    airline: Optional[str] = None,
) -> dict:
    """Return revenue split by class (Economy/Business/First)."""
    df = get_revenue_by_class(year_month_start, year_month_end, airline)
    if df.empty:
        return {}
    total = df["revenue"].sum()
    result = {}
    for _, row in df.iterrows():
        pct = round(row["revenue"] / total * 100, 1) if total else 0
        result[row["booking_class"]] = {
            "revenue":  round(row["revenue"], 2),
            "bookings": int(row["bookings"]),
            "avg_fare": round(row["avg_fare"], 2),
            "pct":      pct,
        }
    return result
