"""
dashboard/components/filters.py — Sidebar filter widgets
Returns filter state dict used by all pages.
"""

import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from config import AIRLINES, BOOKING_CLASSES
from database.db_connect import execute_query


@st.cache_data(ttl=300)
def _get_routes():
    df = execute_query(
        "SELECT route_id, origin || ' → ' || destination AS route FROM routes ORDER BY route"
    )
    return df


def render_sidebar_filters(page_key: str = "default") -> dict:
    """Render sidebar filters and return the selected values as a dict."""
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 🎛️ Filters")

    # Date range
    st.sidebar.markdown("**📅 Date Range**")
    col1, col2 = st.sidebar.columns(2)
    year_start = col1.selectbox("From Year", [2023, 2024], index=0, key=f"yr_start_{page_key}")
    year_end   = col2.selectbox("To Year",   [2023, 2024], index=1, key=f"yr_end_{page_key}")

    month_names = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    month_start = col1.selectbox("Month", month_names, index=0,  key=f"mo_start_{page_key}")
    month_end   = col2.selectbox("Month", month_names, index=11, key=f"mo_end_{page_key}")

    m_start = f"{month_names.index(month_start)+1:02d}"
    m_end   = f"{month_names.index(month_end)+1:02d}"
    ym_start = f"{year_start}-{m_start}"
    ym_end   = f"{year_end}-{m_end}"

    st.sidebar.markdown("---")

    # Airline
    st.sidebar.markdown("**✈️ Airline**")
    airline_opts = ["All Airlines"] + AIRLINES
    selected_airline = st.sidebar.selectbox(
        "Select Airline", airline_opts, index=0, key=f"airline_{page_key}"
    )
    airline = None if selected_airline == "All Airlines" else selected_airline

    # Booking class
    st.sidebar.markdown("**🎫 Booking Class**")
    class_opts = ["All Classes"] + BOOKING_CLASSES
    selected_class = st.sidebar.selectbox(
        "Select Class", class_opts, index=0, key=f"class_{page_key}"
    )
    booking_class = None if selected_class == "All Classes" else selected_class

    st.sidebar.markdown("---")

    return {
        "year_month_start": ym_start,
        "year_month_end":   ym_end,
        "airline":          airline,
        "booking_class":    booking_class,
    }
