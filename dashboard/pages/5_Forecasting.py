"""
dashboard/pages/5_Forecasting.py — Demand & Revenue Forecast (Ultra-Premium)
SARIMA / Holt-Winters with cinematic AI badge and animated KPIs
"""

import sys
from pathlib import Path

import streamlit as st
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from analytics.forecasting import forecast_revenue, seasonal_decomposition
from dashboard.components.filters import render_sidebar_filters
from dashboard.components.charts import forecast_chart, decomposition_chart, apply_theme
from config import PRIMARY_COLOR, ACCENT_COLOR, WARNING_COLOR, FORECAST_MONTHS
import plotly.graph_objects as go

from dashboard.components.styles import inject_premium_styles, render_luxury_header, render_glass_kpi

st.set_page_config(page_title="Forecasting · Airline Analytics", page_icon="🔮", layout="wide")
inject_premium_styles()

with st.sidebar:
    st.html("""
    <div style="text-align:center; padding:16px 0 8px;">
        <div style="font-size:0.65rem; color:#4A5568; text-transform:uppercase; letter-spacing:0.15em; font-weight:700;">Current Page</div>
        <div style="font-size:1.3rem; font-weight:800; color:#C4B5FD; margin-top:4px; font-family:'Space Grotesk',sans-serif;">🔮 Forecasting</div>
    </div>
    """)
    forecast_periods = st.slider("Forecast Horizon (months)", 3, 12, FORECAST_MONTHS, key="fc_periods")
    show_decomp = st.checkbox("Show Seasonal Decomposition", value=True)

filters = render_sidebar_filters("forecast")

render_luxury_header(
    "🔮",
    "Revenue Forecasting",
    f"{forecast_periods}-month forward forecast  ·  SARIMA (preferred) with Holt-Winters fallback"
)

airline = filters.get("airline")

with st.spinner(f"Running {'SARIMA' if not airline else 'forecast'} model..."):
    historical, forecast = forecast_revenue(airline=airline, periods=forecast_periods)

if historical.empty:
    st.error("⚠️ No historical data found. Run the ETL pipeline first.")
    st.stop()

# Animated AI model badge
if not forecast.empty:
    model_name = forecast["model"].iloc[0]
    badge_color = ACCENT_COLOR if model_name == "SARIMA" else PRIMARY_COLOR
    badge_bg    = "rgba(0,212,170,0.12)" if model_name == "SARIMA" else "rgba(108,99,255,0.12)"
    st.html(f"""
    <div style="display:flex; align-items:center; gap:12px; margin-bottom:20px; flex-wrap:wrap;">
        <div style="
            display:inline-flex; align-items:center; gap:8px;
            background:{badge_bg};
            border:1px solid {badge_color}50;
            border-radius:24px;
            padding:8px 20px;
            font-size:0.85rem;
            color:{badge_color};
            font-weight:700;
            font-family:'Space Grotesk',sans-serif;
            letter-spacing:0.04em;
            animation: cardPulseGlow 3s ease-in-out infinite;
        ">
            <span style="font-size:1rem;">🤖</span>
            <span>Active Model: <strong>{model_name}</strong></span>
        </div>
        <div style="
            display:inline-flex; align-items:center; gap:6px;
            background:rgba(108,99,255,0.08);
            border:1px solid rgba(108,99,255,0.2);
            border-radius:20px;
            padding:6px 14px;
            font-size:0.78rem;
            color:#A78BFA;
            font-weight:600;
        ">
            📅 Horizon: {forecast_periods} months
        </div>
    </div>
    """)

# Summary metrics
if not forecast.empty:
    last_actual    = historical["y"].iloc[-1]
    next_forecast  = forecast["yhat"].iloc[0]
    peak_forecast  = forecast["yhat"].max()
    total_forecast = forecast["yhat"].sum()
    delta_pct      = ((next_forecast - last_actual) / last_actual * 100) if last_actual else 0

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_glass_kpi("📅", "Last Actual Month", f"${last_actual/1e3:.1f}K", "Final month of actual metrics")
    with c2:
        delta_icon = "📈" if delta_pct >= 0 else "📉"
        render_glass_kpi(delta_icon, "Next Month Forecast", f"${next_forecast/1e3:.1f}K", f"Predicted growth: {delta_pct:+.1f}%")
    with c3:
        render_glass_kpi("🚀", "Peak Forecast Month", f"${peak_forecast/1e3:.1f}K", "Highest predicted month")
    with c4:
        render_glass_kpi("💰", f"{forecast_periods}M Total Forecast", f"${total_forecast/1e6:.2f}M", "Aggregated future revenue")

st.html("<br>")

tab1, tab2, tab3 = st.tabs(["📈 Forecast Chart", "🌊 Seasonal Decomposition", "📋 Forecast Table"])

# ── Tab 1: Forecast Chart ─────────────────────────────────────────────────────
with tab1:
    fig = forecast_chart(historical, forecast)
    st.plotly_chart(fig, use_container_width=True)

    if not forecast.empty:
        st.html(f"""
        <div style="
            display:inline-flex; align-items:center; gap:8px;
            background:rgba(0,212,170,0.07); border:1px solid rgba(0,212,170,0.18);
            border-radius:8px; padding:8px 14px; margin-top:4px;
            font-size:0.8rem; color:#6B9E9A; font-style:italic;
        ">
            💡 Shaded area = 80% confidence interval &nbsp;·&nbsp;
            Dashed line = {model_name} forecast &nbsp;·&nbsp;
            Model trained on full historical dataset.
        </div>
        """)

    # Forecast vs actual overlay
    if len(historical) >= 6:
        st.html("""
        <div style="height:1px; background:linear-gradient(90deg,transparent,rgba(108,99,255,0.3),transparent); margin:24px 0 16px;"></div>
        <div style="font-size:0.75rem; color:#6C63FF; text-transform:uppercase; letter-spacing:0.12em; font-weight:700; margin-bottom:12px;">
            🔍 Actual vs Fitted (Last 12 Months)
        </div>
        """)
        last_12 = historical.tail(12)
        fig2 = go.Figure()
        fig2.add_trace(go.Bar(
            x=last_12["ds"].dt.strftime("%Y-%m"),
            y=last_12["y"],
            name="Actual",
            marker=dict(
                color=PRIMARY_COLOR,
                line=dict(color="rgba(255,255,255,0.1)", width=1),
            ),
            text=[f"${v/1e3:.0f}K" for v in last_12["y"]],
            textposition="outside",
            textfont=dict(color="#E2E8F0", size=10, family="Space Grotesk"),
        ))
        fig2.update_layout(
            title="Last 12 Months Revenue",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(13,15,30,0.5)",
            font=dict(family="Space Grotesk, Inter, sans-serif", color="#CBD5E0"),
            bargap=0.3,
        )
        fig2.update_xaxes(gridcolor="rgba(108,99,255,0.07)")
        fig2.update_yaxes(gridcolor="rgba(108,99,255,0.07)")
        st.plotly_chart(fig2, use_container_width=True)

# ── Tab 2: Seasonal Decomposition ─────────────────────────────────────────────
with tab2:
    if show_decomp:
        with st.spinner("Running seasonal decomposition..."):
            decomp = seasonal_decomposition(airline=airline)

        if decomp is not None:
            fig_d = decomposition_chart(decomp)
            st.plotly_chart(fig_d, use_container_width=True)
            st.html("""
            <div style="
                display:inline-flex; align-items:center; gap:6px;
                background:rgba(108,99,255,0.07); border:1px solid rgba(108,99,255,0.18);
                border-radius:8px; padding:6px 12px; margin-top:4px;
                font-size:0.78rem; color:#A78BFA; font-style:italic;
            ">
                📊 Additive decomposition: <strong>Revenue = Trend + Seasonal + Residual</strong>
            </div>
            """)
        else:
            st.info("ℹ️ Seasonal decomposition requires at least 24 months of data. "
                    "Current dataset may have fewer months for the selected airline.")
    else:
        st.info("Enable 'Show Seasonal Decomposition' in the sidebar to view this chart.")

# ── Tab 3: Forecast Table ─────────────────────────────────────────────────────
with tab3:
    if not forecast.empty:
        display = forecast.copy()
        display["ds"] = display["ds"].dt.strftime("%Y-%m")
        display.columns = ["Month", "Forecast (USD)", "Lower Bound", "Upper Bound", "Model"]
        display = display.reset_index(drop=True)
        st.dataframe(
            display.style.format({
                "Forecast (USD)": "${:,.0f}",
                "Lower Bound":    "${:,.0f}",
                "Upper Bound":    "${:,.0f}",
            }),
            use_container_width=True,
        )
        csv = display.to_csv(index=False).encode("utf-8")
        st.download_button("⬇️ Download Forecast CSV", csv, "revenue_forecast.csv", "text/csv")
