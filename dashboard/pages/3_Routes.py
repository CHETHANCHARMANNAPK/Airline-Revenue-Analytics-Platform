"""
dashboard/pages/3_Routes.py — Route Profitability Intelligence (Ultra-Premium)
"""

import sys
from pathlib import Path

import streamlit as st
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from analytics.route_profitability import (
    get_profit_per_route, rank_routes_by_margin, get_top_bottom_routes, get_route_bubble_data
)
from analytics.sql_queries import get_top_routes
from dashboard.components.filters import render_sidebar_filters
from dashboard.components.charts import (
    top_routes_bar, route_bubble_chart, profitability_waterfall, apply_theme
)
from config import PRIMARY_COLOR, ACCENT_COLOR, WARNING_COLOR
import plotly.graph_objects as go
import plotly.express as px

st.set_page_config(page_title="Routes · Airline Analytics", page_icon="🗺️", layout="wide")
from dashboard.components.styles import inject_premium_styles, render_luxury_header, render_glass_kpi
inject_premium_styles()

with st.sidebar:
    st.html("""
    <div style="text-align:center; padding:16px 0 8px;">
        <div style="font-size:0.65rem; color:#4A5568; text-transform:uppercase; letter-spacing:0.15em; font-weight:700;">Current Page</div>
        <div style="font-size:1.3rem; font-weight:800; color:#C4B5FD; margin-top:4px; font-family:'Space Grotesk',sans-serif;">🗺️ Routes</div>
    </div>
    """)

filters = render_sidebar_filters("routes")

render_luxury_header(
    "🗺️",
    "Route Profitability",
    f"{filters['year_month_start']} — {filters['year_month_end']}  ·  {'All Airlines' if not filters['airline'] else filters['airline']}"
)

# Load data
with st.spinner("Calculating route profitability..."):
    profit_df = get_profit_per_route(
        filters["year_month_start"], filters["year_month_end"], filters["airline"]
    )
    bubble_df = get_route_bubble_data(
        filters["year_month_start"], filters["year_month_end"], filters["airline"]
    )
    top_routes = get_top_routes(
        n=10, metric="revenue",
        year_month_start=filters["year_month_start"],
        year_month_end=filters["year_month_end"],
        airline=filters["airline"],
    )

# Summary metrics
if not profit_df.empty:
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_glass_kpi("🗺️", "Routes Analysed", str(len(profit_df)), "Active routes in period")
    with c2:
        render_glass_kpi("💰", "Total Revenue", f"${profit_df['revenue'].sum()/1e6:.1f}M", "Consolidated passenger revenue")
    with c3:
        best_route = profit_df.loc[profit_df['margin_pct'].idxmax(), 'route']
        render_glass_kpi("📈", "Best Margin", f"{profit_df['margin_pct'].max():.1f}%", f"Top route: {best_route}")
    with c4:
        render_glass_kpi("💺", "Avg Load Factor", f"{profit_df['avg_load_factor'].mean()*100:.1f}%", "Mean seat occupancy rate")

st.html("""
<div style="height:1px; background:linear-gradient(90deg,transparent,rgba(108,99,255,0.4),rgba(0,212,170,0.3),transparent); margin:28px 0 20px;"></div>
""")

tab1, tab2, tab3, tab4 = st.tabs(["🏆 Top Routes", "💹 Profit Ranking", "🔮 Bubble Chart", "📋 Full Table"])

# ── Tab 1: Top Routes ─────────────────────────────────────────────────────────
with tab1:
    if not top_routes.empty:
        col_a, col_b = st.columns([3, 2])
        with col_a:
            fig1 = top_routes_bar(top_routes, "revenue")
            st.plotly_chart(fig1, use_container_width=True)
        with col_b:
            lf_fig = go.Figure(go.Bar(
                x=top_routes["avg_load_factor"] * 100,
                y=top_routes["route"],
                orientation="h",
                marker=dict(
                    color=[ACCENT_COLOR if v >= 0.8 else PRIMARY_COLOR
                           for v in top_routes["avg_load_factor"]],
                    line=dict(color="rgba(255,255,255,0.1)", width=1),
                ),
                text=[f"{v*100:.1f}%" for v in top_routes["avg_load_factor"]],
                textposition="outside",
                textfont=dict(color="#E2E8F0", size=11),
            ))
            lf_fig.update_layout(
                title="Load Factor — Top Routes",
                xaxis_title="Load Factor (%)",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(13,15,30,0.5)",
                font=dict(family="Space Grotesk, Inter, sans-serif", color="#CBD5E0"),
                height=400,
            )
            lf_fig.update_xaxes(gridcolor="rgba(108,99,255,0.07)")
            lf_fig.update_yaxes(gridcolor="rgba(108,99,255,0.07)")
            st.plotly_chart(lf_fig, use_container_width=True)

# ── Tab 2: Profit Ranking ─────────────────────────────────────────────────────
with tab2:
    if not profit_df.empty:
        top, bottom = get_top_bottom_routes(5, filters["year_month_start"], filters["year_month_end"], filters["airline"])

        col_a, col_b = st.columns(2)
        with col_a:
            st.html("""
            <div style="font-size:0.8rem; font-weight:700; color:#00D4AA; margin-bottom:8px;
                        padding:8px 12px; background:rgba(0,212,170,0.08); border-radius:8px;
                        border-left:3px solid #00D4AA;">
                ✅ Top 5 Routes by Margin
            </div>
            """)
            st.dataframe(
                top[["route","revenue","margin_pct","avg_load_factor","bookings"]]
                .style.format({"revenue": "${:,.0f}", "margin_pct": "{:.1f}%",
                               "avg_load_factor": "{:.1%}"}),
                use_container_width=True, height=220,
            )
        with col_b:
            st.html("""
            <div style="font-size:0.8rem; font-weight:700; color:#FF6B6B; margin-bottom:8px;
                        padding:8px 12px; background:rgba(255,107,107,0.08); border-radius:8px;
                        border-left:3px solid #FF6B6B;">
                ⚠️ Bottom 5 Routes by Margin
            </div>
            """)
            st.dataframe(
                bottom[["route","revenue","margin_pct","avg_load_factor","bookings"]]
                .style.format({"revenue": "${:,.0f}", "margin_pct": "{:.1f}%",
                               "avg_load_factor": "{:.1%}"}),
                use_container_width=True, height=220,
            )

        fig2 = profitability_waterfall(profit_df)
        st.plotly_chart(fig2, use_container_width=True)

# ── Tab 3: Bubble Chart ───────────────────────────────────────────────────────
with tab3:
    if not bubble_df.empty:
        st.html("""
        <div style="
            display:inline-flex; align-items:center; gap:8px;
            background:rgba(108,99,255,0.08); border:1px solid rgba(108,99,255,0.2);
            border-radius:10px; padding:8px 14px; margin-bottom:16px;
            font-size:0.8rem; color:#A78BFA; font-weight:600;
        ">
            💡 <strong>X</strong> = Distance &nbsp;·&nbsp; <strong>Y</strong> = Revenue &nbsp;·&nbsp;
            <strong>Size</strong> = Bookings &nbsp;·&nbsp; <strong>Color</strong> = Load Factor
        </div>
        """)
        fig3 = route_bubble_chart(bubble_df)
        st.plotly_chart(fig3, use_container_width=True)

        st.html("""
        <div style="font-size:0.75rem; color:#6C63FF; text-transform:uppercase; letter-spacing:0.12em; font-weight:700; margin:16px 0 8px;">
            Revenue vs Distance (with trendline)
        </div>
        """)
        fig4 = px.scatter(
            bubble_df, x="distance_km", y="revenue",
            trendline="ols",
            hover_name="route",
            color_discrete_sequence=[PRIMARY_COLOR],
            labels={"distance_km": "Distance (km)", "revenue": "Revenue (USD)"},
        )
        fig4.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(13,15,30,0.5)",
            font=dict(family="Space Grotesk, Inter, sans-serif", color="#CBD5E0"),
        )
        fig4.update_xaxes(gridcolor="rgba(108,99,255,0.07)")
        fig4.update_yaxes(gridcolor="rgba(108,99,255,0.07)")
        st.plotly_chart(fig4, use_container_width=True)

# ── Tab 4: Full Table ─────────────────────────────────────────────────────────
with tab4:
    if not profit_df.empty:
        display_cols = ["route", "distance_km", "revenue", "bookings",
                        "avg_load_factor", "avg_yield", "margin_pct", "profit"]
        st.dataframe(
            profit_df[display_cols].style.format({
                "revenue": "${:,.0f}", "profit": "${:,.0f}",
                "avg_load_factor": "{:.1%}", "margin_pct": "{:.1f}%",
                "avg_yield": "${:.5f}", "distance_km": "{:,.0f} km",
            }),
            use_container_width=True,
        )
        csv = profit_df.to_csv(index=False).encode("utf-8")
        st.download_button("⬇️ Download Route Profitability CSV", csv, "route_profitability.csv", "text/csv")
