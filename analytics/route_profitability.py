"""
analytics/route_profitability.py — Cost vs revenue per route, margin ranking
"""

import sys
from pathlib import Path
from typing import Optional

import pandas as pd
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from analytics.sql_queries import get_route_profitability
from config import COST_PER_KM, FUEL_SURCHARGE


def get_profit_per_route(
    year_month_start: str = "2023-01",
    year_month_end:   str = "2024-12",
    airline: Optional[str] = None,
) -> pd.DataFrame:
    df = get_route_profitability(year_month_start, year_month_end, airline)
    if df.empty:
        return df

    # Refined operating cost model
    # Total operating cost ≈ (cost_per_km + fuel_surcharge) × distance × estimated_flights
    df["cost_per_km_total"] = (COST_PER_KM + FUEL_SURCHARGE) * df["distance_km"]
    df["margin_pct"] = np.where(
        df["revenue"] > 0,
        (df["profit"] / df["revenue"]) * 100,
        0.0,
    )
    df["revenue_per_booking"] = df["revenue"] / df["bookings"].replace(0, np.nan)
    return df


def rank_routes_by_margin(
    year_month_start: str = "2023-01",
    year_month_end:   str = "2024-12",
    airline: Optional[str] = None,
    ascending: bool = False,
) -> pd.DataFrame:
    df = get_profit_per_route(year_month_start, year_month_end, airline)
    if df.empty:
        return df
    return df.sort_values("margin_pct", ascending=ascending).reset_index(drop=True)


def get_top_bottom_routes(
    n: int = 5,
    year_month_start: str = "2023-01",
    year_month_end:   str = "2024-12",
    airline: Optional[str] = None,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    df = rank_routes_by_margin(year_month_start, year_month_end, airline)
    top    = df.head(n).copy()
    bottom = df.tail(n).copy()
    return top, bottom


def get_route_bubble_data(
    year_month_start: str = "2023-01",
    year_month_end:   str = "2024-12",
    airline: Optional[str] = None,
) -> pd.DataFrame:
    """Return data for bubble chart: x=distance, y=revenue, size=bookings, color=load_factor."""
    df = get_profit_per_route(year_month_start, year_month_end, airline)
    return df[["route", "distance_km", "revenue", "bookings",
               "avg_load_factor", "margin_pct", "profit"]].copy()
