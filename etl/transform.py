"""
etl/transform.py — Feature engineering: KPIs, load factor, RPK, yield, PRASK
Reads from SQLite tables and writes enriched data back.
"""

import sys
import logging
from pathlib import Path

import pandas as pd
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from database.db_connect import execute_query, execute_write

logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(levelname)s  %(message)s")
log = logging.getLogger(__name__)


def load_raw_data() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Load flights, bookings, routes from DB."""
    log.info("Loading raw data from DB...")
    flights  = execute_query("SELECT * FROM flights")
    bookings = execute_query("SELECT * FROM bookings")
    routes   = execute_query("SELECT route_id, distance_km, base_cost_usd FROM routes")
    return flights, bookings, routes


def compute_flight_metrics(flights: pd.DataFrame, routes: pd.DataFrame) -> pd.DataFrame:
    """
    Add per-flight computed columns:
      load_factor, ASK, RPK (aggregated from actual bookings later in aggregate.py)
    """
    df = flights.merge(routes, on="route_id", how="left")
    df["flight_date"] = pd.to_datetime(df["flight_date"])
    df["year_month"]  = df["flight_date"].dt.to_period("M").astype(str)

    # Load factor
    df["load_factor"] = np.where(
        df["total_seats"] > 0,
        df["booked_seats"] / df["total_seats"],
        0.0,
    )

    # Available Seat Kilometres
    df["ask"] = df["total_seats"] * df["distance_km"]

    # Revenue Passenger Kilometres (approximation at flight level)
    df["rpk"] = df["booked_seats"] * df["distance_km"]

    log.info(f"  Computed metrics for {len(df):,} flights")
    return df


def compute_booking_metrics(bookings: pd.DataFrame, flights_enriched: pd.DataFrame) -> pd.DataFrame:
    """Join bookings with enriched flights to get per-booking KPIs."""
    log.info("Joining bookings with flight metrics...")
    cols = ["flight_id", "route_id", "airline", "flight_date", "year_month",
            "distance_km", "total_seats", "ask", "load_factor"]
    df = bookings.merge(flights_enriched[cols], on="flight_id", how="left")
    df["booking_date"] = pd.to_datetime(df["booking_date"])

    # Yield = fare / distance  (revenue per RPK proxy)
    df["yield_per_km"] = df["fare_usd"] / df["distance_km"].replace(0, np.nan)

    # PRASK proxy at booking level: fare / ASK per seat
    # (True PRASK is computed at route/month aggregate level)
    df["prask_proxy"]  = df["fare_usd"] / (df["ask"] / df["total_seats"]).replace(0, np.nan)

    log.info(f"  Enriched {len(df):,} booking rows")
    return df


def run():
    flights, bookings, routes = load_raw_data()
    flights_enriched           = compute_flight_metrics(flights, routes)
    bookings_enriched          = compute_booking_metrics(bookings, flights_enriched)

    log.info("Saving processed data...")
    from config import PROCESSED_DIR
    flights_enriched.to_csv(PROCESSED_DIR / "flights_enriched.csv", index=False)
    bookings_enriched.to_csv(PROCESSED_DIR / "bookings_enriched.csv", index=False)
    log.info("[OK] Transform complete.")
    return flights_enriched, bookings_enriched


if __name__ == "__main__":
    run()
