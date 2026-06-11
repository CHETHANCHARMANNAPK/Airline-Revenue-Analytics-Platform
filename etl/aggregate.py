"""
etl/aggregate.py — Pre-aggregate enriched data into revenue_summary table
Groups by: route, airline, year_month, booking_class
"""

import sys
import logging
from pathlib import Path

import pandas as pd
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from database.db_connect import execute_query, execute_write, bulk_insert_df

logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(levelname)s  %(message)s")
log = logging.getLogger(__name__)


def build_revenue_summary() -> pd.DataFrame:
    log.info("Aggregating bookings → revenue_summary...")

    sql = """
    SELECT
        b.booking_id,
        b.flight_id,
        b.booking_class,
        b.fare_usd,
        b.booking_date,
        f.route_id,
        f.airline,
        f.flight_date,
        f.total_seats,
        f.booked_seats,
        r.distance_km
    FROM bookings  b
    JOIN flights   f ON b.flight_id  = f.flight_id
    JOIN routes    r ON f.route_id   = r.route_id
    WHERE f.status != 'Cancelled'
    """
    df = execute_query(sql)

    if df.empty:
        log.warning("No data found — skipping aggregation")
        return pd.DataFrame()

    df["flight_date"]  = pd.to_datetime(df["flight_date"])
    df["year_month"]   = df["flight_date"].dt.to_period("M").astype(str)

    # Count bookings and revenue
    grp = df.groupby(["route_id", "airline", "year_month", "booking_class"], as_index=False)

    agg = grp.agg(
        total_bookings = ("booking_id",    "count"),
        total_revenue  = ("fare_usd",      "sum"),
        avg_fare       = ("fare_usd",      "mean"),
        total_seats    = ("total_seats",   "sum"),
        booked_seats   = ("booked_seats",  "sum"),
        distance_km    = ("distance_km",   "first"),
    )

    # Computed KPIs
    agg["load_factor"] = np.where(
        agg["total_seats"] > 0,
        agg["booked_seats"] / agg["total_seats"],
        0.0,
    )
    agg["rpk"]         = agg["booked_seats"] * agg["distance_km"]
    agg["ask"]         = agg["total_seats"]  * agg["distance_km"]
    agg["yield_usd"]   = np.where(
        agg["rpk"] > 0, agg["total_revenue"] / agg["rpk"], 0.0
    )
    agg["prask"]       = np.where(
        agg["ask"] > 0, agg["total_revenue"] / agg["ask"], 0.0
    )

    # Drop helper column
    agg = agg.drop(columns=["distance_km"])

    log.info(f"  → {len(agg):,} aggregate rows produced")
    return agg


def run():
    execute_write("DELETE FROM revenue_summary")
    summary = build_revenue_summary()
    if not summary.empty:
        bulk_insert_df(summary, "revenue_summary", if_exists="append")
        log.info("[OK] revenue_summary populated")
    return summary


if __name__ == "__main__":
    run()
