"""
data/sample/generate_sample_data.py
Generates realistic synthetic airline data (fully vectorized - fast).
  - routes.csv      (30 routes)
  - passengers.csv  (5,000 passengers)
  - flights.csv     (~6,000 flights over 2 years)
  - bookings.csv    (~45,000 bookings)
"""

import sys
import random
from pathlib import Path
from datetime import datetime, timedelta

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from config import RAW_DIR, AIRLINES, BOOKING_CLASSES, CLASS_FARE_MULTIPLIER

rng = np.random.default_rng(42)
random.seed(42)

# ── 1. Routes ─────────────────────────────────────────────────────────────────
ROUTE_DATA = [
    ("JFK", "LAX",  4500, 180, "Domestic"),
    ("JFK", "LHR",  5570, 220, "International"),
    ("LAX", "SFO",   560,  70, "Domestic"),
    ("ORD", "MIA",  2200, 140, "Domestic"),
    ("DFW", "ATL",  1600, 120, "Domestic"),
    ("SFO", "SEA",  1300,  95, "Domestic"),
    ("BOS", "DCA",   720,  80, "Domestic"),
    ("LHR", "CDG",   450,  90, "International"),
    ("LHR", "DXB",  5500, 210, "International"),
    ("DXB", "BOM",  2200, 130, "International"),
    ("SIN", "NRT",  5300, 200, "International"),
    ("SIN", "SYD",  6300, 230, "International"),
    ("HKG", "PVG",  1200, 100, "International"),
    ("ICN", "NRT",  1200,  90, "International"),
    ("CDG", "FRA",   480,  85, "International"),
    ("AMS", "MAD",  1600, 110, "International"),
    ("GRU", "EZE",  2200, 140, "International"),
    ("MEX", "LAX",  2800, 150, "International"),
    ("YYZ", "ORD",   700,  90, "International"),
    ("MIA", "GRU",  7700, 260, "International"),
    ("JFK", "CDG",  5840, 230, "International"),
    ("LAX", "NRT",  8800, 290, "International"),
    ("LHR", "JNB",  9000, 310, "International"),
    ("DXB", "SIN",  5800, 215, "International"),
    ("SYD", "LAX", 12100, 380, "International"),
    ("ORD", "LHR",  6300, 240, "International"),
    ("ATL", "LHR",  7100, 255, "International"),
    ("DFW", "NRT",  9700, 320, "International"),
    ("MUC", "LHR",  1400, 105, "International"),
    ("ZRH", "JFK",  6300, 245, "International"),
]

def build_routes() -> pd.DataFrame:
    rows = []
    for i, (orig, dest, dist, cost, region) in enumerate(ROUTE_DATA):
        rows.append({
            "route_id":         f"RT{i+1:03d}",
            "origin":           orig,
            "destination":      dest,
            "distance_km":      dist,
            "base_cost_usd":    cost,
            "region":           region,
            "is_international": int(region == "International"),
        })
    return pd.DataFrame(rows)


# ── 2. Passengers ─────────────────────────────────────────────────────────────
FIRST_NAMES = ["James","Mary","John","Patricia","Robert","Jennifer","Michael","Linda",
               "William","Barbara","David","Susan","Richard","Jessica","Joseph","Sarah",
               "Thomas","Karen","Charles","Lisa","Priya","Rahul","Wei","Mei","Carlos",
               "Sofia","Ahmed","Fatima","Yuki","Kenji","Amara","Kofi","Elena","Ivan"]
LAST_NAMES  = ["Smith","Johnson","Williams","Brown","Jones","Garcia","Miller","Davis",
               "Rodriguez","Martinez","Hernandez","Lopez","Wilson","Anderson","Taylor",
               "Thomas","Moore","Jackson","Martin","Lee","Patel","Kim","Chen","Wang",
               "Singh","Nguyen","Müller","Rossi","Silva","Yamamoto","Okafor","Ivanov"]
COUNTRIES   = ["US","GB","DE","FR","IN","CN","JP","AU","BR","CA","SG","AE","ZA","KR","MX"]
FF_TIERS    = ["None","None","None","None","Silver","Silver","Gold","Platinum"]

def build_passengers(n: int = 5000) -> pd.DataFrame:
    fn_idx   = rng.integers(0, len(FIRST_NAMES), n)
    ln_idx   = rng.integers(0, len(LAST_NAMES),  n)
    ct_idx   = rng.integers(0, len(COUNTRIES),   n)
    tier_idx = rng.integers(0, len(FF_TIERS),    n)
    return pd.DataFrame({
        "passenger_id":        [f"PAX{i+1:05d}" for i in range(n)],
        "full_name":           [f"{FIRST_NAMES[f]} {LAST_NAMES[l]}" for f, l in zip(fn_idx, ln_idx)],
        "nationality":         [COUNTRIES[c] for c in ct_idx],
        "frequent_flyer_tier": [FF_TIERS[t]  for t in tier_idx],
    })


# ── 3. Flights (vectorized) ───────────────────────────────────────────────────
AIRCRAFT_BY_DIST = [
    # (min_km, max_km, types, seat_min, seat_max)
    (0,    1000,  ["Embraer E190", "Bombardier CRJ-900", "Airbus A220"],       80, 120),
    (1000, 5000,  ["Boeing 737-800", "Airbus A320", "Boeing 737 MAX"],        150, 189),
    (5000, 99999, ["Boeing 777-300", "Airbus A350", "Boeing 787-9"],          270, 350),
]

def pick_aircraft_type(dist_km: float) -> tuple[str, int]:
    for mn, mx, types, smin, smax in AIRCRAFT_BY_DIST:
        if mn <= dist_km < mx:
            return random.choice(types), int(rng.integers(smin, smax + 1))
    return "Boeing 777-300", 300

def build_flights(routes: pd.DataFrame) -> pd.DataFrame:
    """Generate flights for each route for every day in 2023-2024."""
    start = datetime(2023, 1, 1)
    n_days = 730   # 2 years

    all_dates = pd.date_range(start, periods=n_days, freq="D")

    records = []
    fid = 1

    for _, route in routes.iterrows():
        dist = route["distance_km"]

        # Flights per day: short = 3, medium = 2, long = 1
        if dist < 1000:
            slots_per_day = 3
        elif dist < 5000:
            slots_per_day = 2
        else:
            slots_per_day = 1

        aircraft_type, total_seats = pick_aircraft_type(dist)

        # Generate a date×slot matrix and randomly drop ~35%
        n_slots = n_days * slots_per_day
        keep    = rng.random(n_slots) > 0.35

        dep_hours  = rng.integers(5, 23, n_slots)
        dep_mins   = rng.choice([0, 15, 30, 45], n_slots)
        airlines   = rng.choice(AIRLINES, n_slots)
        statuses   = rng.choice(
            ["Completed", "Delayed", "Cancelled"],
            n_slots, p=[0.88, 0.09, 0.03]
        )
        flight_time_h = max(1, int(dist / 850))

        slot_idx = 0
        for day_i, date in enumerate(all_dates):
            for _ in range(slots_per_day):
                if keep[slot_idx]:
                    dep_h = int(dep_hours[slot_idx])
                    dep_m = int(dep_mins[slot_idx])
                    arr_h = (dep_h + flight_time_h) % 24
                    records.append({
                        "flight_id":     f"FL{fid:06d}",
                        "route_id":      route["route_id"],
                        "airline":       airlines[slot_idx],
                        "flight_date":   date.strftime("%Y-%m-%d"),
                        "departure_time": f"{dep_h:02d}:{dep_m:02d}",
                        "arrival_time":  f"{arr_h:02d}:{dep_m:02d}",
                        "status":        statuses[slot_idx],
                        "aircraft_type": aircraft_type,
                        "total_seats":   total_seats,
                        "booked_seats":  0,
                    })
                    fid += 1
                slot_idx += 1

    return pd.DataFrame(records)


# ── 4. Bookings (vectorized) ──────────────────────────────────────────────────
def build_bookings(
    flights: pd.DataFrame,
    routes:  pd.DataFrame,
    passengers: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Generate bookings using vectorized operations."""

    # Filter out cancelled flights
    active = flights[flights["status"] != "Cancelled"].copy()
    active = active.merge(
        routes[["route_id", "distance_km", "base_cost_usd"]], on="route_id", how="left"
    )
    active["flight_date_dt"] = pd.to_datetime(active["flight_date"])
    active["month_num"]      = active["flight_date_dt"].dt.month

    pax_ids = passengers["passenger_id"].values
    class_weights = [0.78, 0.17, 0.05]

    booking_rows = []
    bid = 1

    # Process in chunks for speed
    for _, fl in active.iterrows():
        seats    = int(fl["total_seats"])
        dist_km  = float(fl["distance_km"])
        base_c   = float(fl["base_cost_usd"])
        month    = int(fl["month_num"])

        # Seasonal factor
        seasonal = 1.15 if month in [6, 7, 8, 12] else 0.95

        # Base load factor
        if dist_km < 1000:
            base_lf = rng.uniform(0.62, 0.90)
        elif dist_km < 5000:
            base_lf = rng.uniform(0.67, 0.88)
        else:
            base_lf = rng.uniform(0.72, 0.96)

        n_book = int(min(seats * base_lf * seasonal, seats * 0.97))
        if n_book == 0:
            continue

        classes     = rng.choice(BOOKING_CLASSES, n_book, p=class_weights)
        multipliers = np.array([CLASS_FARE_MULTIPLIER[c] for c in classes])
        noise       = rng.uniform(0.85, 1.25, n_book)
        fares       = np.round(base_c * multipliers * noise, 2)

        days_before = rng.integers(1, 121, n_book)
        flight_dt   = fl["flight_date_dt"]
        booking_dts = [(flight_dt - timedelta(days=int(d))).strftime("%Y-%m-%d")
                       for d in days_before]

        pax_sample = rng.choice(pax_ids, n_book, replace=True)

        for i in range(n_book):
            booking_rows.append({
                "booking_id":    f"BK{bid:07d}",
                "flight_id":     fl["flight_id"],
                "passenger_id":  pax_sample[i],
                "booking_class": classes[i],
                "fare_usd":      float(fares[i]),
                "booking_date":  booking_dts[i],
                "status":        "Confirmed",
            })
            bid += 1

        flights.loc[flights["flight_id"] == fl["flight_id"], "booked_seats"] = n_book

    return pd.DataFrame(booking_rows), flights


# ── Main ──────────────────────────────────────────────────────────────────────
def main():
    print("[1/4] Building routes...")
    routes = build_routes()
    print(f"      -> {len(routes)} routes")

    print("[2/4] Building passengers...")
    passengers = build_passengers(5000)
    print(f"      -> {len(passengers):,} passengers")

    print("[3/4] Building flights (vectorized)...")
    flights = build_flights(routes)
    print(f"      -> {len(flights):,} flights")

    print("[4/4] Building bookings...")
    bookings, flights = build_bookings(flights, routes, passengers)
    print(f"      -> {len(bookings):,} bookings")

    # Save
    routes.to_csv(RAW_DIR / "routes.csv",         index=False)
    passengers.to_csv(RAW_DIR / "passengers.csv", index=False)
    flights.to_csv(RAW_DIR / "flights.csv",       index=False)
    bookings.to_csv(RAW_DIR / "bookings.csv",     index=False)

    print(f"\nAll CSVs saved to: {RAW_DIR}")
    print(f"   routes.csv      : {len(routes):>7,} rows")
    print(f"   passengers.csv  : {len(passengers):>7,} rows")
    print(f"   flights.csv     : {len(flights):>7,} rows")
    print(f"   bookings.csv    : {len(bookings):>7,} rows")


if __name__ == "__main__":
    main()
