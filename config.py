"""
config.py — Central configuration for Airline Revenue Analytics Platform
"""

import os
from pathlib import Path

# ── Project root ────────────────────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent

# ── Data paths ───────────────────────────────────────────────────────────────
DATA_DIR        = BASE_DIR / "data"
RAW_DIR         = DATA_DIR / "raw"
PROCESSED_DIR   = DATA_DIR / "processed"
SAMPLE_DIR      = DATA_DIR / "sample"

# ── Database ─────────────────────────────────────────────────────────────────
DATABASE_DIR    = BASE_DIR / "database"
DB_PATH         = DATABASE_DIR / "airline_revenue.db"
SCHEMA_PATH     = DATABASE_DIR / "schema.sql"

# Set DB_URL to a PostgreSQL URL to switch backends, e.g.:
# DB_URL = "postgresql://user:pass@localhost:5432/airline_revenue"
DB_URL          = f"sqlite:///{DB_PATH}"

# ── CSV file names ────────────────────────────────────────────────────────────
FLIGHTS_CSV     = RAW_DIR / "flights.csv"
BOOKINGS_CSV    = RAW_DIR / "bookings.csv"
ROUTES_CSV      = RAW_DIR / "routes.csv"
PASSENGERS_CSV  = RAW_DIR / "passengers.csv"

# ── Analytics constants ───────────────────────────────────────────────────────
COST_PER_KM     = 0.08          # USD per seat-km operating cost
FUEL_SURCHARGE  = 0.012         # USD per seat-km fuel component
FORECAST_MONTHS = 6             # how many months ahead to forecast

# ── Airlines in the sample dataset ───────────────────────────────────────────
AIRLINES = [
    "SkyWave Air",
    "Aurora Airlines",
    "NovaStar",
    "BlueCrest Airways",
    "Zenith Express",
]

# ── Booking classes ───────────────────────────────────────────────────────────
BOOKING_CLASSES = ["Economy", "Business", "First"]

CLASS_FARE_MULTIPLIER = {
    "Economy":  1.0,
    "Business": 3.2,
    "First":    6.5,
}

# ── Chart / UI theme ──────────────────────────────────────────────────────────
CHART_THEME     = "plotly_dark"
PRIMARY_COLOR   = "#6C63FF"
ACCENT_COLOR    = "#00D4AA"
WARNING_COLOR   = "#FF6B6B"
NEUTRAL_COLOR   = "#A0AEC0"
BG_COLOR        = "#0F1117"
CARD_BG         = "#1A1D2E"

AIRLINE_COLORS  = {
    "SkyWave Air":       "#6C63FF",
    "Aurora Airlines":   "#00D4AA",
    "NovaStar":          "#FF6B6B",
    "BlueCrest Airways": "#FFD93D",
    "Zenith Express":    "#4ECDC4",
}

# ── Streamlit page config ─────────────────────────────────────────────────────
PAGE_TITLE      = "Airline Revenue Analytics"
PAGE_ICON       = "✈️"
LAYOUT          = "wide"

# ── Export ────────────────────────────────────────────────────────────────────
REPORTS_DIR     = BASE_DIR / "reports"
EXPORT_DIR      = BASE_DIR / "exports"

# Ensure critical directories exist
for _d in [RAW_DIR, PROCESSED_DIR, SAMPLE_DIR, DATABASE_DIR, REPORTS_DIR, EXPORT_DIR]:
    _d.mkdir(parents=True, exist_ok=True)
