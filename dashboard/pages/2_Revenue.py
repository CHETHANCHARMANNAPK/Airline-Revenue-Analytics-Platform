"""
dashboard/pages/2_Revenue.py — Revenue Deep-Dive (Ultra-Premium)
"""

import sys
from pathlib import Path

import streamlit as st
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from analytics.revenue_metrics import get_yoy_comparison, get_revenue_breakdown
from analytics.sql_queries import (
    get_monthly_revenue, get_revenue_by_airline, get_revenue_by_class,
    get_booking_window_distribution
)
from dashboard.components.filters import render_sidebar_filters
from dashboard.components.charts import (
    revenue_trend_line, revenue_by_airline_bar, revenue_by_class_donut,
    yoy_comparison_bar, apply_theme
)
import plotly.graph_objects as go
import plotly.express as px
from config import PRIMARY_COLOR, ACCENT_COLOR, WARNING_COLOR, AIRLINE_COLORS
from dashboard.components.styles import inject_premium_styles, render_luxury_header, render_glass_kpi

st.set_page_config(page_title="Revenue · Airline Analytics", page_icon="💰", layout="wide")
inject_premium_styles()

with st.sidebar:
    st.html("""
    <div style="text-align:center; padding:16px 0 8px;">
        <div style="font-size:0.65rem; color:#4A5568; text-transform:uppercase; letter-spacing:0.15em; font-weight:700;">Current Page</div>
        <div style="font-size:1.3rem; font-weight:800; color:#C4B5FD; margin-top:4px; font-family:'Space Grotesk',sans-serif;">💰 Revenue</div>
    </div>
    """)

filters = render_sidebar_filters("revenue")

render_luxury_header(
    "💰",
    "Revenue Deep-Dive",
    f"{filters['year_month_start']} — {filters['year_month_end']}  ·  {'All Airlines' if not filters['airline'] else filters['airline']}"
)

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📈 Monthly Trend", "🏢 By Airline", "🎫 By Class", "📅 Year-over-Year", "🪟 Booking Window"
])

# ── Tab 1: Monthly Trend ──────────────────────────────────────────────────────
with tab1:
    rev_df = get_monthly_revenue(airline=filters["airline"])
    mask   = (rev_df["year_month"] >= filters["year_month_start"]) & \
             (rev_df["year_month"] <= filters["year_month_end"])
    rev_df = rev_df[mask]

    if not rev_df.empty:
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            render_glass_kpi("💰", "Total Revenue", f"${rev_df['revenue'].sum()/1e6:.2f}M", "Consolidated Period Revenue")
        with c2:
            render_glass_kpi("📅", "Avg Monthly", f"${rev_df['revenue'].mean()/1e3:.1f}K", "Mean Monthly Performance")
        with c3:
            peak_month = rev_df.loc[rev_df['revenue'].idxmax(), 'year_month']
            render_glass_kpi("🚀", "Peak Month", f"${rev_df['revenue'].max()/1e3:.1f}K", f"Highest in {peak_month}")
        with c4:
            render_glass_kpi("📊", "Avg Yield", f"${rev_df['avg_yield'].mean():.5f}/km", "Revenue per passenger-kilometer")

        st.html("<br>")
        fig = revenue_trend_line(rev_df, "Monthly Revenue Trend")
        st.plotly_chart(fig, use_container_width=True)

        # Yield and PRASK trend
        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(
            x=rev_df["year_month"], y=rev_df["avg_yield"],
            mode="lines+markers", name="Yield (USD/km)",
            line=dict(color=ACCENT_COLOR, width=2.5),
            marker=dict(size=6, color=ACCENT_COLOR,
                        line=dict(width=1, color="rgba(255,255,255,0.3)")),
            fill="tozeroy", fillcolor="rgba(0,212,170,0.08)",
        ))
        fig2.add_trace(go.Scatter(
            x=rev_df["year_month"], y=rev_df["avg_prask"],
            mode="lines+markers", name="PRASK (USD/km)",
            line=dict(color=WARNING_COLOR, width=2.5),
            marker=dict(size=6, color=WARNING_COLOR,
                        line=dict(width=1, color="rgba(255,255,255,0.3)")),
        ))
        fig2.update_layout(
            title="Yield & PRASK Trend",
            xaxis_title="Month", yaxis_title="USD per km",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(13,15,30,0.5)",
            font=dict(family="Space Grotesk, Inter, sans-serif", color="#CBD5E0"),
            legend=dict(bgcolor="rgba(10,12,28,0.8)", bordercolor="rgba(108,99,255,0.2)", borderwidth=1),
        )
        fig2.update_xaxes(gridcolor="rgba(108,99,255,0.07)")
        fig2.update_yaxes(gridcolor="rgba(108,99,255,0.07)")
        st.plotly_chart(fig2, use_container_width=True)

# ── Tab 2: By Airline ─────────────────────────────────────────────────────────
with tab2:
    airline_df = get_revenue_by_airline(
        filters["year_month_start"], filters["year_month_end"], filters["booking_class"]
    )
    if not airline_df.empty:
        fig3 = revenue_by_airline_bar(airline_df)
        st.plotly_chart(fig3, use_container_width=True)

        from analytics.sql_queries import get_revenue_by_class
        class_airline = get_revenue_by_class(
            filters["year_month_start"], filters["year_month_end"]
        )
        st.html("""
        <div style="font-size:0.75rem; color:#00D4AA; text-transform:uppercase; letter-spacing:0.12em; font-weight:700; margin:16px 0 8px;">
            Revenue Split by Class
        </div>
        """)
        st.dataframe(
            airline_df[["airline","revenue","bookings","avg_load_factor","avg_yield"]]
            .style.format({
                "revenue": "${:,.0f}", "avg_load_factor": "{:.1%}",
                "avg_yield": "${:.5f}",
            }),
            use_container_width=True,
        )

# ── Tab 3: By Class ───────────────────────────────────────────────────────────
with tab3:
    class_df = get_revenue_by_class(
        filters["year_month_start"], filters["year_month_end"], filters["airline"]
    )
    if not class_df.empty:
        col_a, col_b = st.columns([1, 1])
        with col_a:
            fig4 = revenue_by_class_donut(class_df)
            st.plotly_chart(fig4, use_container_width=True)
        with col_b:
            fig5 = go.Figure(go.Bar(
                x=class_df["booking_class"], y=class_df["revenue"],
                marker=dict(
                    color=[PRIMARY_COLOR, ACCENT_COLOR, WARNING_COLOR],
                    line=dict(color="rgba(255,255,255,0.1)", width=1),
                ),
                text=[f"${v/1e3:.0f}K" for v in class_df["revenue"]],
                textposition="outside",
                textfont=dict(color="#E2E8F0", size=11, family="Space Grotesk"),
            ))
            fig5.update_layout(
                title="Revenue by Booking Class",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(13,15,30,0.5)",
                font=dict(family="Space Grotesk, Inter, sans-serif", color="#CBD5E0"),
                bargap=0.35,
            )
            fig5.update_xaxes(gridcolor="rgba(108,99,255,0.07)")
            fig5.update_yaxes(gridcolor="rgba(108,99,255,0.07)")
            st.plotly_chart(fig5, use_container_width=True)

        # Class breakdown table
        breakdown = get_revenue_breakdown(
            filters["year_month_start"], filters["year_month_end"], filters["airline"]
        )
        rows = []
        for cls, d in breakdown.items():
            rows.append({"Class": cls, "Revenue": f"${d['revenue']:,.0f}",
                         "Bookings": f"{d['bookings']:,}", "Avg Fare": f"${d['avg_fare']:,.2f}",
                         "Share": f"{d['pct']:.1f}%"})
        if rows:
            st.dataframe(pd.DataFrame(rows), use_container_width=True)

# ── Tab 4: Year-over-Year ─────────────────────────────────────────────────────
with tab4:
    pivot = get_yoy_comparison("revenue", filters["airline"])
    if not pivot.empty:
        fig6 = yoy_comparison_bar(pivot)
        st.plotly_chart(fig6, use_container_width=True)

        pivot_bk = get_yoy_comparison("bookings", filters["airline"])
        if not pivot_bk.empty:
            fig7 = yoy_comparison_bar(pivot_bk)
            fig7.update_layout(title="Year-over-Year Bookings Comparison")
            st.plotly_chart(fig7, use_container_width=True)

# ── Tab 5: Booking Window ─────────────────────────────────────────────────────
with tab5:
    bw_df = get_booking_window_distribution(
        filters["year_month_start"], filters["year_month_end"]
    )
    if not bw_df.empty:
        bw_df = bw_df[bw_df["days_before"].between(0, 120)]
        fig8 = px.scatter(
            bw_df, x="days_before", y="avg_fare", size="bookings",
            color="booking_class",
            color_discrete_map={"Economy": PRIMARY_COLOR, "Business": ACCENT_COLOR, "First": WARNING_COLOR},
            title="Fare vs Days Before Departure",
            labels={"days_before": "Days Before Departure", "avg_fare": "Avg Fare (USD)"},
        )
        fig8.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(13,15,30,0.5)",
            font=dict(family="Space Grotesk, Inter, sans-serif", color="#CBD5E0"),
            legend=dict(bgcolor="rgba(10,12,28,0.8)", bordercolor="rgba(108,99,255,0.2)", borderwidth=1),
        )
        fig8.update_xaxes(gridcolor="rgba(108,99,255,0.07)")
        fig8.update_yaxes(gridcolor="rgba(108,99,255,0.07)")
        st.plotly_chart(fig8, use_container_width=True)
        st.caption("💡 Last-minute bookings (< 7 days) typically show higher fares in Business/First class.")

# Export
st.html("""
<div style="height:1px; background:linear-gradient(90deg,transparent,rgba(108,99,255,0.3),transparent); margin:24px 0 16px;"></div>
""")
with st.expander("⬇️ Export Revenue Data"):
    export_df = get_monthly_revenue(airline=filters["airline"])
    mask = (export_df["year_month"] >= filters["year_month_start"]) & \
           (export_df["year_month"] <= filters["year_month_end"])
    export_df = export_df[mask]
    csv = export_df.to_csv(index=False).encode("utf-8")
    st.download_button("Download Monthly Revenue CSV", csv, "monthly_revenue.csv", "text/csv")
