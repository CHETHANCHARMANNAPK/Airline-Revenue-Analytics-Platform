"""
analytics/sql_queries.py — Reusable SQL query library
All functions return pandas DataFrames via db_connect.execute_query()
"""

import sys
from pathlib import Path
from typing import Optional

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from database.db_connect import execute_query


# ── Revenue ───────────────────────────────────────────────────────────────────

def get_monthly_revenue(
    airline: Optional[str] = None,
    route_id: Optional[str] = None,
    booking_class: Optional[str] = None,
):
    where, params = _build_where(airline=airline, route_id=route_id, booking_class=booking_class)
    sql = f"""
    SELECT year_month,
           SUM(total_revenue)  AS revenue,
           SUM(total_bookings) AS bookings,
           AVG(load_factor)    AS avg_load_factor,
           SUM(rpk)            AS rpk,
           SUM(ask)            AS ask,
           AVG(yield_usd)      AS avg_yield,
           AVG(prask)          AS avg_prask
    FROM revenue_summary
    {where}
    GROUP BY year_month
    ORDER BY year_month
    """
    return execute_query(sql, params)


def get_revenue_by_airline(
    year_month_start: str = "2023-01",
    year_month_end:   str = "2024-12",
    booking_class: Optional[str] = None,
):
    extra = f"AND booking_class = '{booking_class}'" if booking_class else ""
    sql = f"""
    SELECT airline,
           SUM(total_revenue)  AS revenue,
           SUM(total_bookings) AS bookings,
           AVG(load_factor)    AS avg_load_factor,
           SUM(rpk)            AS rpk,
           AVG(yield_usd)      AS avg_yield
    FROM revenue_summary
    WHERE year_month BETWEEN '{year_month_start}' AND '{year_month_end}'
    {extra}
    GROUP BY airline
    ORDER BY revenue DESC
    """
    return execute_query(sql)


def get_revenue_by_class(
    year_month_start: str = "2023-01",
    year_month_end:   str = "2024-12",
    airline: Optional[str] = None,
):
    extra = f"AND airline = '{airline}'" if airline else ""
    sql = f"""
    SELECT booking_class,
           SUM(total_revenue)  AS revenue,
           SUM(total_bookings) AS bookings,
           AVG(avg_fare)       AS avg_fare
    FROM revenue_summary
    WHERE year_month BETWEEN '{year_month_start}' AND '{year_month_end}'
    {extra}
    GROUP BY booking_class
    ORDER BY revenue DESC
    """
    return execute_query(sql)


def get_top_routes(
    n: int = 10,
    metric: str = "revenue",
    year_month_start: str = "2023-01",
    year_month_end:   str = "2024-12",
    airline: Optional[str] = None,
):
    extra = f"AND airline = '{airline}'" if airline else ""
    metric_col = {
        "revenue":     "SUM(rs.total_revenue)",
        "bookings":    "SUM(rs.total_bookings)",
        "load_factor": "AVG(rs.load_factor)",
        "yield":       "AVG(rs.yield_usd)",
    }.get(metric, "SUM(rs.total_revenue)")

    sql = f"""
    SELECT rt.origin || ' → ' || rt.destination AS route,
           rs.route_id,
           {metric_col}                AS metric_value,
           SUM(rs.total_revenue)      AS revenue,
           SUM(rs.total_bookings)     AS bookings,
           AVG(rs.load_factor)        AS avg_load_factor,
           rt.distance_km
    FROM revenue_summary rs
    JOIN routes rt ON rs.route_id = rt.route_id
    WHERE rs.year_month BETWEEN '{year_month_start}' AND '{year_month_end}'
    {extra}
    GROUP BY rs.route_id, route
    ORDER BY metric_value DESC
    LIMIT {n}
    """
    return execute_query(sql)


def get_kpi_summary(
    year_month_start: str = "2023-01",
    year_month_end:   str = "2024-12",
    airline: Optional[str] = None,
):
    extra = f"AND airline = '{airline}'" if airline else ""
    sql = f"""
    SELECT
        SUM(total_revenue)              AS total_revenue,
        SUM(total_bookings)             AS total_bookings,
        AVG(load_factor)                AS avg_load_factor,
        SUM(rpk)                        AS total_rpk,
        SUM(ask)                        AS total_ask,
        AVG(yield_usd)                  AS avg_yield,
        AVG(prask)                      AS avg_prask,
        AVG(avg_fare)                   AS overall_avg_fare,
        COUNT(DISTINCT route_id)        AS active_routes,
        COUNT(DISTINCT airline)         AS active_airlines
    FROM revenue_summary
    WHERE year_month BETWEEN '{year_month_start}' AND '{year_month_end}'
    {extra}
    """
    return execute_query(sql)


# ── Load factor ───────────────────────────────────────────────────────────────

def get_load_factor_heatmap(
    year_month_start: str = "2023-01",
    year_month_end:   str = "2024-12",
    airline: Optional[str] = None,
):
    extra = f"AND rs.airline = '{airline}'" if airline else ""
    sql = f"""
    SELECT rt.origin || '→' || rt.destination AS route,
           rs.year_month,
           AVG(rs.load_factor) AS load_factor
    FROM revenue_summary rs
    JOIN routes rt ON rs.route_id = rt.route_id
    WHERE rs.year_month BETWEEN '{year_month_start}' AND '{year_month_end}'
    {extra}
    GROUP BY rs.route_id, rs.year_month
    ORDER BY route, rs.year_month
    """
    return execute_query(sql)


def get_load_factor_by_class(
    year_month_start: str = "2023-01",
    year_month_end:   str = "2024-12",
):
    sql = f"""
    SELECT year_month, booking_class, AVG(load_factor) AS load_factor
    FROM revenue_summary
    WHERE year_month BETWEEN '{year_month_start}' AND '{year_month_end}'
    GROUP BY year_month, booking_class
    ORDER BY year_month, booking_class
    """
    return execute_query(sql)


# ── Route profitability ───────────────────────────────────────────────────────

def get_route_profitability(
    year_month_start: str = "2023-01",
    year_month_end:   str = "2024-12",
    airline: Optional[str] = None,
):
    extra = f"AND rs.airline = '{airline}'" if airline else ""
    sql = f"""
    SELECT rt.origin || ' → ' || rt.destination AS route,
           rs.route_id,
           rt.distance_km,
           SUM(rs.total_revenue)           AS revenue,
           SUM(rs.total_bookings)          AS bookings,
           AVG(rs.load_factor)             AS avg_load_factor,
           SUM(rs.rpk)                     AS total_rpk,
           AVG(rs.yield_usd)               AS avg_yield,
           AVG(rs.prask)                   AS avg_prask,
           rt.base_cost_usd * COUNT(DISTINCT rs.year_month) AS estimated_cost,
           SUM(rs.total_revenue) - (rt.base_cost_usd * COUNT(DISTINCT rs.year_month)) AS profit
    FROM revenue_summary rs
    JOIN routes rt ON rs.route_id = rt.route_id
    WHERE rs.year_month BETWEEN '{year_month_start}' AND '{year_month_end}'
    {extra}
    GROUP BY rs.route_id, route, rt.distance_km, rt.base_cost_usd
    ORDER BY profit DESC
    """
    return execute_query(sql)


# ── Booking window ────────────────────────────────────────────────────────────

def get_booking_window_distribution(
    year_month_start: str = "2023-01",
    year_month_end:   str = "2024-12",
):
    sql = f"""
    SELECT
        CAST(julianday(f.flight_date) - julianday(b.booking_date) AS INTEGER) AS days_before,
        b.booking_class,
        AVG(b.fare_usd) AS avg_fare,
        COUNT(*)        AS bookings
    FROM bookings b
    JOIN flights  f ON b.flight_id = f.flight_id
    WHERE strftime('%Y-%m', f.flight_date) BETWEEN '{year_month_start}' AND '{year_month_end}'
      AND f.status != 'Cancelled'
    GROUP BY days_before, b.booking_class
    ORDER BY days_before
    """
    return execute_query(sql)


# ── Helpers ───────────────────────────────────────────────────────────────────

def _build_where(**kwargs) -> tuple[str, list]:
    conditions, params = [], []
    if kwargs.get("airline"):
        conditions.append("airline = ?")
        params.append(kwargs["airline"])
    if kwargs.get("route_id"):
        conditions.append("route_id = ?")
        params.append(kwargs["route_id"])
    if kwargs.get("booking_class"):
        conditions.append("booking_class = ?")
        params.append(kwargs["booking_class"])
    if kwargs.get("year_month_start") and kwargs.get("year_month_end"):
        conditions.append("year_month BETWEEN ? AND ?")
        params.extend([kwargs["year_month_start"], kwargs["year_month_end"]])
    where = ("WHERE " + " AND ".join(conditions)) if conditions else ""
    return where, params
