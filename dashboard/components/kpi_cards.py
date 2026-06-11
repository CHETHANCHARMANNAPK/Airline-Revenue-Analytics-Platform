"""
dashboard/components/kpi_cards.py — Metric card layout with delta indicators
"""

import streamlit as st


def fmt_currency(val: float) -> str:
    if val >= 1_000_000_000:
        return f"${val/1_000_000_000:.2f}B"
    if val >= 1_000_000:
        return f"${val/1_000_000:.2f}M"
    if val >= 1_000:
        return f"${val/1_000:.1f}K"
    return f"${val:.2f}"


def fmt_number(val: float) -> str:
    if val >= 1_000_000_000:
        return f"{val/1_000_000_000:.2f}B"
    if val >= 1_000_000:
        return f"{val/1_000_000:.2f}M"
    if val >= 1_000:
        return f"{val/1_000:.1f}K"
    return f"{val:,.0f}"


from dashboard.components.styles import render_glass_kpi


def render_kpi_cards(kpis: dict):
    """Render 5 KPI metric cards in a single row."""
    if not kpis:
        st.warning("No KPI data available. Run the ETL pipeline first.")
        return

    cols = st.columns(5)
    cards = [
        {
            "icon": "💰",
            "label": "Total Revenue",
            "value": fmt_currency(kpis.get("total_revenue", 0)),
            "help":  "Total passenger revenue in period",
        },
        {
            "icon": "🎫",
            "label": "Total Bookings",
            "value": fmt_number(kpis.get("total_bookings", 0)),
            "help":  "Total confirmed bookings",
        },
        {
            "icon": "💺",
            "label": "Avg Load Factor",
            "value": f"{kpis.get('avg_load_factor', 0)*100:.1f}%",
            "help":  "Average seat occupancy across routes",
        },
        {
            "icon": "📍",
            "label": "RPK",
            "value": fmt_number(kpis.get("total_rpk", 0)),
            "help":  "Revenue Passenger Kilometres",
        },
        {
            "icon": "📊",
            "label": "Avg Yield",
            "value": f"${kpis.get('avg_yield', 0):.4f}/km",
            "help":  "Average revenue per RPK (USD)",
        },
    ]

    for col, card in zip(cols, cards):
        with col:
            render_glass_kpi(
                icon=card["icon"],
                label=card["label"],
                value=card["value"],
                description=card["help"],
            )


def render_secondary_kpis(kpis: dict):
    """Render 4 secondary KPI cards."""
    if not kpis:
        return

    cols = st.columns(4)
    cards = [
        {
            "icon": "✈️",
            "label": "Active Routes",
            "value": str(kpis.get("active_routes", 0)),
            "help":  "Distinct routes with bookings",
        },
        {
            "icon": "🏢",
            "label": "Airlines",
            "value": str(kpis.get("active_airlines", 0)),
            "help":  "Number of operating airlines",
        },
        {
            "icon": "💵",
            "label": "Avg Fare",
            "value": fmt_currency(kpis.get("overall_avg_fare", 0)),
            "help":  "Average ticket price across all classes",
        },
        {
            "icon": "📈",
            "label": "PRASK",
            "value": f"${kpis.get('avg_prask', 0):.4f}/km",
            "help":  "Passenger Revenue per Available Seat Km",
        },
    ]

    for col, card in zip(cols, cards):
        with col:
            render_glass_kpi(
                icon=card["icon"],
                label=card["label"],
                value=card["value"],
                description=card["help"],
            )
