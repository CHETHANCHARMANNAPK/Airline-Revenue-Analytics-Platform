-- database/schema.sql — All CREATE TABLE statements for the Airline Revenue Analytics DB
-- This file is read by db_connect.py to initialise the SQLite database.

CREATE TABLE IF NOT EXISTS routes (
    route_id        TEXT PRIMARY KEY,
    origin          TEXT NOT NULL,
    destination     TEXT NOT NULL,
    distance_km     REAL NOT NULL,
    base_cost_usd   REAL NOT NULL,
    region          TEXT,
    is_international INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS flights (
    flight_id       TEXT PRIMARY KEY,
    route_id        TEXT NOT NULL,
    airline         TEXT NOT NULL,
    flight_date     DATE NOT NULL,
    departure_time  TEXT,
    arrival_time    TEXT,
    status          TEXT DEFAULT 'Completed',
    aircraft_type   TEXT,
    total_seats     INTEGER NOT NULL,
    booked_seats    INTEGER DEFAULT 0,
    FOREIGN KEY (route_id) REFERENCES routes(route_id)
);

CREATE TABLE IF NOT EXISTS passengers (
    passenger_id        TEXT PRIMARY KEY,
    full_name           TEXT,
    nationality         TEXT,
    frequent_flyer_tier TEXT DEFAULT 'None'
);

CREATE TABLE IF NOT EXISTS bookings (
    booking_id      TEXT PRIMARY KEY,
    flight_id       TEXT NOT NULL,
    passenger_id    TEXT NOT NULL,
    booking_class   TEXT NOT NULL,
    fare_usd        REAL NOT NULL,
    booking_date    DATE NOT NULL,
    status          TEXT DEFAULT 'Confirmed',
    FOREIGN KEY (flight_id)    REFERENCES flights(flight_id),
    FOREIGN KEY (passenger_id) REFERENCES passengers(passenger_id)
);

CREATE TABLE IF NOT EXISTS revenue_summary (
    summary_id      INTEGER PRIMARY KEY AUTOINCREMENT,
    route_id        TEXT,
    airline         TEXT,
    year_month      TEXT,
    booking_class   TEXT,
    total_bookings  INTEGER,
    total_revenue   REAL,
    total_seats     INTEGER,
    booked_seats    INTEGER,
    load_factor     REAL,
    rpk             REAL,
    ask             REAL,
    yield_usd       REAL,
    prask           REAL,
    avg_fare        REAL,
    FOREIGN KEY (route_id) REFERENCES routes(route_id)
);

CREATE INDEX IF NOT EXISTS idx_flights_date     ON flights(flight_date);
CREATE INDEX IF NOT EXISTS idx_flights_airline  ON flights(airline);
CREATE INDEX IF NOT EXISTS idx_bookings_flight  ON bookings(flight_id);
CREATE INDEX IF NOT EXISTS idx_bookings_date    ON bookings(booking_date);
CREATE INDEX IF NOT EXISTS idx_summary_month    ON revenue_summary(year_month);
CREATE INDEX IF NOT EXISTS idx_summary_route    ON revenue_summary(route_id);
