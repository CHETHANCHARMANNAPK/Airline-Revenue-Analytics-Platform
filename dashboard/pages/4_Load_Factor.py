"""
dashboard/pages/4_Load_Factor.py — Seat Utilisation & Occupancy Analytics (Ultra-Premium)
"""

import sys
from pathlib import Path

import streamlit as st
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from analytics.load_factor import (
    get_heatmap_pivot, get_peak_vs_offpeak, get_utilisation_by_class, get_occupancy_summary
)
from analytics.sql_queries import get_monthly_revenue, get_load_factor_heatmap
from dashboard.components.filters import render_sidebar_filters
from dashboard.components.charts import (
    load_factor_heatmap, load_factor_trend, gauge_chart, apply_theme
)
from config import PRIMARY_COLOR, ACCENT_COLOR, WARNING_COLOR
import plotly.graph_objects as go
import plotly.express as px

st.set_page_config(page_title="Load Factor · Airline Analytics", page_icon="💺", layout="wide")
from dashboard.components.styles import inject_premium_styles, render_luxury_header, render_glass_kpi
inject_premium_styles()

with st.sidebar:
    st.html("""
    <div style="text-align:center; padding:16px 0 8px;">
        <div style="font-size:0.65rem; color:#4A5568; text-transform:uppercase; letter-spacing:0.15em; font-weight:700;">Current Page</div>
        <div style="font-size:1.3rem; font-weight:800; color:#C4B5FD; margin-top:4px; font-family:'Space Grotesk',sans-serif;">💺 Load Factor</div>
    </div>
    """)
    top_n = st.slider("Routes in Heatmap", 5, 30, 15, key="heatmap_routes")

filters = render_sidebar_filters("load_factor")

render_luxury_header(
    "💺",
    "Load Factor & Occupancy",
    f"{filters['year_month_start']} — {filters['year_month_end']}  ·  {'All Airlines' if not filters['airline'] else filters['airline']}"
)

with st.spinner("Computing occupancy metrics..."):
    occ_summary = get_occupancy_summary(
        filters["year_month_start"], filters["year_month_end"], filters["airline"]
    )
    rev_df = get_monthly_revenue(airline=filters["airline"])
    mask   = (rev_df["year_month"] >= filters["year_month_start"]) & \
             (rev_df["year_month"] <= filters["year_month_end"])
    rev_df = rev_df[mask]

# Gauge cards row
if occ_summary:
    g1, g2, g3, g4 = st.columns(4)
    with g1:
        fig = gauge_chart(occ_summary.get("avg_load_factor", 0), "Avg Load Factor")
        st.plotly_chart(fig, use_container_width=True)
    with g2:
        fig2 = gauge_chart(occ_summary.get("max_load_factor", 0), "Peak Load Factor")
        st.plotly_chart(fig2, use_container_width=True)
    with g3:
        fig3 = gauge_chart(occ_summary.get("min_load_factor", 0), "Min Load Factor")
        st.plotly_chart(fig3, use_container_width=True)
    with g4:
        attainment = min(occ_summary.get("avg_load_factor", 0) / 0.80, 1.0)
        fig4 = gauge_chart(attainment, "Target Attainment (80%)")
        st.plotly_chart(fig4, use_container_width=True)

st.html("""
<div style="height:1px; background:linear-gradient(90deg,transparent,rgba(108,99,255,0.4),rgba(0,212,170,0.3),transparent); margin:20px 0;"></div>
""")

tab1, tab2, tab3 = st.tabs(["🔥 Heatmap", "📈 Trend Analysis", "🌙 Peak vs Off-Peak"])

# ── Tab 1: Heatmap ────────────────────────────────────────────────────────────
with tab1:
    with st.spinner("Building heatmap..."):
        pivot = get_heatmap_pivot(
            filters["year_month_start"], filters["year_month_end"],
            filters["airline"], top_n_routes=top_n
        )

    if not pivot.empty:
        fig_hm = load_factor_heatmap(pivot)
        st.plotly_chart(fig_hm, use_container_width=True)
        st.html("""
        <div style="
            display:inline-flex; align-items:center; gap:8px;
            background:rgba(108,99,255,0.08); border:1px solid rgba(108,99,255,0.18);
            border-radius:8px; padding:6px 12px; margin-top:4px;
            font-size:0.78rem; color:#A78BFA;
        ">
            🟣 <strong>Purple</strong> = High utilisation &nbsp;·&nbsp;
            🌑 <strong>Dark</strong> = Low &nbsp;·&nbsp;
            🟢 <strong>Green threshold</strong> = ≥80%
        </div>
        """)
    else:
        st.warning("No heatmap data for selected filters.")

# ── Tab 2: Trend Analysis ─────────────────────────────────────────────────────
with tab2:
    col_a, col_b = st.columns([2, 1])
    with col_a:
        if not rev_df.empty:
            fig_trend = load_factor_trend(rev_df)
            st.plotly_chart(fig_trend, use_container_width=True)
    with col_b:
        class_df = get_utilisation_by_class(
            filters["year_month_start"], filters["year_month_end"]
        )
        if not class_df.empty:
            fig_cls = px.line(
                class_df, x="year_month", y="load_factor",
                color="booking_class",
                color_discrete_map={"Economy": PRIMARY_COLOR, "Business": ACCENT_COLOR, "First": WARNING_COLOR},
                title="Load Factor by Class",
                labels={"load_factor": "Load Factor", "year_month": "Month"},
                line_shape="spline",
            )
            fig_cls.update_yaxes(tickformat=".0%")
            fig_cls.update_traces(line=dict(width=2.5))
            fig_cls.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(13,15,30,0.5)",
                font=dict(family="Space Grotesk, Inter, sans-serif", color="#CBD5E0"),
                legend=dict(bgcolor="rgba(10,12,28,0.8)", bordercolor="rgba(108,99,255,0.2)", borderwidth=1),
            )
            fig_cls.update_xaxes(gridcolor="rgba(108,99,255,0.07)")
            fig_cls.update_yaxes(gridcolor="rgba(108,99,255,0.07)")
            st.plotly_chart(fig_cls, use_container_width=True)

# ── Tab 3: Peak vs Off-Peak ───────────────────────────────────────────────────
with tab3:
    peak_df = get_peak_vs_offpeak(
        filters["year_month_start"], filters["year_month_end"], filters["airline"]
    )
    if not peak_df.empty:
        col_a, col_b = st.columns(2)
        with col_a:
            fig_pk = go.Figure(go.Bar(
                x=peak_df["season"],
                y=peak_df["avg_load_factor"] * 100,
                marker=dict(
                    color=[ACCENT_COLOR, PRIMARY_COLOR],
                    line=dict(color="rgba(255,255,255,0.1)", width=1),
                ),
                text=[f"{v*100:.1f}%" for v in peak_df["avg_load_factor"]],
                textposition="outside",
                textfont=dict(color="#E2E8F0", size=13, family="Space Grotesk"),
            ))
            fig_pk.update_layout(
                title="Avg Load Factor: Peak vs Off-Peak",
                yaxis_title="Load Factor (%)",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(13,15,30,0.5)",
                font=dict(family="Space Grotesk, Inter, sans-serif", color="#CBD5E0"),
                bargap=0.4,
            )
            fig_pk.update_xaxes(gridcolor="rgba(108,99,255,0.07)")
            fig_pk.update_yaxes(gridcolor="rgba(108,99,255,0.07)")
            st.plotly_chart(fig_pk, use_container_width=True)
        with col_b:
            fig_rev = go.Figure(go.Bar(
                x=peak_df["season"],
                y=peak_df["avg_revenue"],
                marker=dict(
                    color=[ACCENT_COLOR, PRIMARY_COLOR],
                    line=dict(color="rgba(255,255,255,0.1)", width=1),
                ),
                text=[f"${v/1e3:.0f}K" for v in peak_df["avg_revenue"]],
                textposition="outside",
                textfont=dict(color="#E2E8F0", size=13, family="Space Grotesk"),
            ))
            fig_rev.update_layout(
                title="Avg Monthly Revenue: Peak vs Off-Peak",
                yaxis_title="Revenue (USD)",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(13,15,30,0.5)",
                font=dict(family="Space Grotesk, Inter, sans-serif", color="#CBD5E0"),
                bargap=0.4,
            )
            fig_rev.update_xaxes(gridcolor="rgba(108,99,255,0.07)")
            fig_rev.update_yaxes(gridcolor="rgba(108,99,255,0.07)")
            st.plotly_chart(fig_rev, use_container_width=True)

        st.dataframe(
            peak_df.style.format({
                "avg_load_factor": "{:.1%}", "avg_revenue": "${:,.0f}"
            }),
            use_container_width=True,
        )
        st.html("""
        <div style="
            display:inline-flex; align-items:center; gap:8px; margin-top:8px;
            background:rgba(0,212,170,0.08); border:1px solid rgba(0,212,170,0.2);
            border-radius:8px; padding:8px 14px;
            font-size:0.82rem; color:#00D4AA;
        ">
            📌 <strong>Peak months</strong>: June, July, August, December —
            typically 10–20% higher load factors.
        </div>
        """)
