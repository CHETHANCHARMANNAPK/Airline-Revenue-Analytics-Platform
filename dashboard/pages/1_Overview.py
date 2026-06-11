"""
dashboard/pages/1_Overview.py — KPI Summary Dashboard (Ultra-Premium)
"""

import sys
from pathlib import Path

import streamlit as st
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from config import PRIMARY_COLOR, ACCENT_COLOR, CARD_BG
from analytics.revenue_metrics import get_revenue_kpis, get_revenue_breakdown
from analytics.sql_queries import get_monthly_revenue, get_top_routes, get_revenue_by_class
from dashboard.components.filters import render_sidebar_filters
from dashboard.components.kpi_cards import render_kpi_cards, render_secondary_kpis
from dashboard.components.charts import (
    revenue_trend_line, revenue_by_class_donut, top_routes_bar, apply_theme
)
from database.db_connect import execute_query
import plotly.graph_objects as go

from dashboard.components.styles import inject_premium_styles, render_luxury_header, render_glass_kpi

st.set_page_config(page_title="Overview · Airline Analytics", page_icon="📊", layout="wide")
inject_premium_styles()

# Sidebar
with st.sidebar:
    st.html("""
    <div style="text-align:center; padding:16px 0 8px;">
        <div style="font-size:0.65rem; color:#4A5568; text-transform:uppercase; letter-spacing:0.15em; font-weight:700;">Current Page</div>
        <div style="font-size:1.3rem; font-weight:800; color:#C4B5FD; margin-top:4px; font-family:'Space Grotesk',sans-serif;">📊 Overview</div>
    </div>
    """)

filters = render_sidebar_filters("overview")

# Header
render_luxury_header(
    "📊",
    "Executive Overview",
    f"{filters['year_month_start']} — {filters['year_month_end']}  ·  {'All Airlines' if not filters['airline'] else filters['airline']}"
)

# KPIs
with st.spinner("Loading KPIs..."):
    kpis = get_revenue_kpis(
        filters["year_month_start"], filters["year_month_end"], filters["airline"]
    )

render_kpi_cards(kpis)
st.html("<br>")
render_secondary_kpis(kpis)

# Animated divider
st.html("""
<div style="height:1px; background:linear-gradient(90deg,transparent,rgba(108,99,255,0.4),rgba(0,212,170,0.3),transparent); margin:28px 0 24px;"></div>
""")

# Main charts row
col_left, col_right = st.columns([2, 1])

with col_left:
    st.html("""
    <div style="font-size:0.75rem; color:#6C63FF; text-transform:uppercase; letter-spacing:0.12em; font-weight:700; margin-bottom:8px;">
        📈 Revenue Trend
    </div>
    """)
    with st.spinner("Loading revenue trend..."):
        rev_df = get_monthly_revenue(airline=filters["airline"])
        mask   = (rev_df["year_month"] >= filters["year_month_start"]) & \
                 (rev_df["year_month"] <= filters["year_month_end"])
        rev_df = rev_df[mask]

    if not rev_df.empty:
        fig = revenue_trend_line(rev_df, "Monthly Revenue Trend")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No revenue data for selected filters.")

with col_right:
    st.html("""
    <div style="font-size:0.75rem; color:#00D4AA; text-transform:uppercase; letter-spacing:0.12em; font-weight:700; margin-bottom:8px;">
        🎫 Class Mix
    </div>
    """)
    with st.spinner("Loading class mix..."):
        class_df = get_revenue_by_class(
            filters["year_month_start"], filters["year_month_end"], filters["airline"]
        )
    if not class_df.empty:
        fig2 = revenue_by_class_donut(class_df)
        st.plotly_chart(fig2, use_container_width=True)

# Top routes row
st.html("""
<div style="height:1px; background:linear-gradient(90deg,transparent,rgba(108,99,255,0.3),transparent); margin:16px 0 20px;"></div>
<div style="font-size:0.75rem; color:#6C63FF; text-transform:uppercase; letter-spacing:0.12em; font-weight:700; margin-bottom:12px;">
    🏆 Top Routes by Revenue
</div>
""")

with st.spinner("Loading top routes..."):
    routes_df = get_top_routes(
        n=10,
        metric="revenue",
        year_month_start=filters["year_month_start"],
        year_month_end=filters["year_month_end"],
        airline=filters["airline"],
    )

if not routes_df.empty:
    fig3 = top_routes_bar(routes_df, "revenue")
    st.plotly_chart(fig3, use_container_width=True)

# Recent bookings table
st.html("""
<div style="height:1px; background:linear-gradient(90deg,transparent,rgba(108,99,255,0.3),transparent); margin:16px 0 20px;"></div>
<div style="font-size:0.75rem; color:#6C63FF; text-transform:uppercase; letter-spacing:0.12em; font-weight:700; margin-bottom:12px;">
    📋 Recent Bookings
</div>
""")

with st.spinner("Loading recent bookings..."):
    recent = execute_query("""
        SELECT b.booking_id, f.airline, r.origin || ' → ' || r.destination AS route,
               b.booking_class, b.fare_usd, b.booking_date, b.status
        FROM bookings b
        JOIN flights f ON b.flight_id  = f.flight_id
        JOIN routes  r ON f.route_id   = r.route_id
        ORDER BY b.booking_date DESC
        LIMIT 50
    """)

if not recent.empty:
    st.dataframe(
        recent.style.format({"fare_usd": "${:.2f}"}),
        use_container_width=True,
        height=320,
    )
    csv = recent.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Download Recent Bookings CSV", csv, "recent_bookings.csv", "text/csv")
