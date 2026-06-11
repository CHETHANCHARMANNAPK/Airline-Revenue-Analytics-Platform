"""
etl/ingest.py — Load CSVs into SQLite: validate columns, deduplicate, insert
"""

import sys
import logging
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from config import FLIGHTS_CSV, BOOKINGS_CSV, ROUTES_CSV, PASSENGERS_CSV
from database.db_connect import bulk_insert_df, init_db, execute_query

logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(levelname)s  %(message)s")
log = logging.getLogger(__name__)

# Expected columns for each CSV
SCHEMA = {
    "routes":     ["route_id", "origin", "destination", "distance_km",
                   "base_cost_usd", "region", "is_international"],
    "passengers": ["passenger_id", "full_name", "nationality", "frequent_flyer_tier"],
    "flights":    ["flight_id", "route_id", "airline", "flight_date",
                   "departure_time", "arrival_time", "status",
                   "aircraft_type", "total_seats", "booked_seats"],
    "bookings":   ["booking_id", "flight_id", "passenger_id",
                   "booking_class", "fare_usd", "booking_date", "status"],
}

PK = {
    "routes": "route_id", "passengers": "passenger_id",
    "flights": "flight_id", "bookings": "booking_id",
}


def validate(df: pd.DataFrame, table: str) -> pd.DataFrame:
    missing = [c for c in SCHEMA[table] if c not in df.columns]
    if missing:
        raise ValueError(f"[{table}] Missing columns: {missing}")

    before = len(df)
    df = df.drop_duplicates(subset=[PK[table]])
    dupes = before - len(df)
    if dupes:
        log.warning(f"[{table}] Dropped {dupes:,} duplicate rows")

    df = df.dropna(subset=[PK[table]])
    return df[SCHEMA[table]]


def load_table(csv_path: Path, table: str) -> pd.DataFrame:
    log.info(f"Loading {csv_path.name}...")
    df = pd.read_csv(csv_path, low_memory=False)
    df = validate(df, table)
    log.info(f"  → {len(df):,} rows validated for [{table}]")
    return df


def clear_all_tables():
    """Delete all rows in child-first order to satisfy FK constraints."""
    from database.db_connect import execute_write
    # Disable FK enforcement during bulk delete, then re-enable
    execute_write("PRAGMA foreign_keys = OFF")
    for table in ["bookings", "revenue_summary", "flights", "passengers", "routes"]:
        try:
            execute_write(f"DELETE FROM {table}")
            log.info(f"  Cleared [{table}]")
        except Exception as e:
            log.warning(f"  Could not clear [{table}]: {e}")
    execute_write("PRAGMA foreign_keys = ON")


def ingest_all(truncate: bool = True):
    """Load all CSVs, validate, deduplicate, insert into SQLite."""
    init_db()

    tables = [
        (ROUTES_CSV,     "routes"),
        (PASSENGERS_CSV, "passengers"),
        (FLIGHTS_CSV,    "flights"),
        (BOOKINGS_CSV,   "bookings"),
    ]

    # Clear all tables once upfront (child→parent order) instead of per-table
    if truncate:
        log.info("  Clearing all existing data (child-first order)...")
        clear_all_tables()

    for csv_path, table in tables:
        if not csv_path.exists():
            log.error(f"CSV not found: {csv_path}")
            raise FileNotFoundError(f"Missing: {csv_path}")

        df = load_table(csv_path, table)
        bulk_insert_df(df, table, if_exists="append")
        count = execute_query(f"SELECT COUNT(*) AS n FROM {table}").iloc[0]["n"]
        log.info(f"  [OK] [{table}] - {count:,} rows in DB")

    log.info("Ingestion complete.")


if __name__ == "__main__":
    ingest_all()
