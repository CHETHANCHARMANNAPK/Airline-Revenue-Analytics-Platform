"""
dashboard/components/charts.py — Reusable Plotly chart builders
"""

import sys
from pathlib import Path
from typing import Optional

import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from config import (
    CHART_THEME, PRIMARY_COLOR, ACCENT_COLOR, WARNING_COLOR,
    NEUTRAL_COLOR, BG_COLOR, CARD_BG, AIRLINE_COLORS
)

# Shared layout defaults
_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(13,15,30,0.5)",
    font=dict(family="Space Grotesk, Plus Jakarta Sans, Inter, sans-serif", color="#CBD5E0", size=12),
    margin=dict(l=40, r=20, t=55, b=40),
    legend=dict(
        bgcolor="rgba(8,10,22,0.88)",
        bordercolor="rgba(108,99,255,0.22)",
        borderwidth=1,
        font=dict(size=11),
    ),
    title=dict(font=dict(size=15, color="#E2E8F0", family="Space Grotesk, sans-serif")),
)


def apply_theme(fig: go.Figure) -> go.Figure:
    fig.update_layout(**_LAYOUT)
    fig.update_xaxes(
        gridcolor="rgba(108,99,255,0.07)",
        zerolinecolor="rgba(108,99,255,0.18)",
        tickfont=dict(size=11, color="#718096"),
    )
    fig.update_yaxes(
        gridcolor="rgba(108,99,255,0.07)",
        zerolinecolor="rgba(108,99,255,0.18)",
        tickfont=dict(size=11, color="#718096"),
    )
    return fig


# ── Revenue Charts ────────────────────────────────────────────────────────────

def revenue_trend_line(df: pd.DataFrame, title: str = "Monthly Revenue Trend") -> go.Figure:
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df["year_month"], y=df["revenue"],
        mode="lines+markers",
        name="Revenue",
        line=dict(color=PRIMARY_COLOR, width=3, shape="spline"),
        marker=dict(
            size=7, color=PRIMARY_COLOR,
            line=dict(width=1.5, color="rgba(255,255,255,0.25)"),
        ),
        fill="tozeroy",
        fillcolor="rgba(108,99,255,0.12)",
        hovertemplate="<b>%{x}</b><br>Revenue: $%{y:,.0f}<extra></extra>",
    ))
    fig.update_layout(title=title, xaxis_title="Month", yaxis_title="Revenue (USD)")
    return apply_theme(fig)


def revenue_by_airline_bar(df: pd.DataFrame) -> go.Figure:
    colors = [AIRLINE_COLORS.get(a, PRIMARY_COLOR) for a in df["airline"]]
    fig = go.Figure(go.Bar(
        x=df["airline"], y=df["revenue"],
        marker_color=colors,
        text=[f"${v/1e6:.1f}M" for v in df["revenue"]],
        textposition="outside",
    ))
    fig.update_layout(title="Revenue by Airline", xaxis_title="Airline", yaxis_title="Revenue (USD)")
    return apply_theme(fig)


def revenue_by_class_donut(df: pd.DataFrame) -> go.Figure:
    colors = [PRIMARY_COLOR, ACCENT_COLOR, WARNING_COLOR]
    fig = go.Figure(go.Pie(
        labels=df["booking_class"],
        values=df["revenue"],
        hole=0.55,
        marker_colors=colors,
        textinfo="label+percent",
        hovertemplate="<b>%{label}</b><br>Revenue: $%{value:,.0f}<br>Share: %{percent}<extra></extra>",
    ))
    fig.update_layout(title="Revenue by Booking Class")
    return apply_theme(fig)


def yoy_comparison_bar(pivot: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    years = [c for c in pivot.columns if c != "month"]
    palette = [PRIMARY_COLOR, ACCENT_COLOR, WARNING_COLOR]
    for i, yr in enumerate(years):
        if yr in pivot.columns:
            fig.add_trace(go.Bar(
                name=str(yr),
                x=pivot["month"],
                y=pivot[yr],
                marker_color=palette[i % len(palette)],
            ))
    fig.update_layout(
        title="Year-over-Year Revenue Comparison",
        barmode="group",
        xaxis_title="Month",
        yaxis_title="Revenue (USD)",
    )
    return apply_theme(fig)


# ── Route Charts ──────────────────────────────────────────────────────────────

def top_routes_bar(df: pd.DataFrame, metric: str = "revenue") -> go.Figure:
    df = df.sort_values("metric_value", ascending=True)
    fig = go.Figure(go.Bar(
        x=df["metric_value"], y=df["route"],
        orientation="h",
        marker=dict(
            color=df["metric_value"],
            colorscale=[[0, "#1A1D2E"], [0.5, PRIMARY_COLOR], [1, ACCENT_COLOR]],
            showscale=False,
        ),
        text=[f"${v/1e3:.0f}K" if metric == "revenue" else f"{v:.2f}" for v in df["metric_value"]],
        textposition="outside",
    ))
    fig.update_layout(
        title=f"Top Routes by {metric.replace('_',' ').title()}",
        xaxis_title=metric.replace("_", " ").title(),
        height=max(350, len(df) * 40),
    )
    return apply_theme(fig)


def route_bubble_chart(df: pd.DataFrame) -> go.Figure:
    fig = px.scatter(
        df,
        x="distance_km",
        y="revenue",
        size="bookings",
        color="avg_load_factor",
        hover_name="route",
        color_continuous_scale=[[0, "#1A1D2E"], [0.5, PRIMARY_COLOR], [1, ACCENT_COLOR]],
        size_max=50,
        labels={
            "distance_km":     "Distance (km)",
            "revenue":         "Revenue (USD)",
            "avg_load_factor": "Load Factor",
            "bookings":        "Bookings",
        },
        hover_data={"margin_pct": ":.1f"},
    )
    fig.update_layout(title="Route Profitability Bubble Chart")
    return apply_theme(fig)


def profitability_waterfall(df: pd.DataFrame, top_n: int = 15) -> go.Figure:
    df = df.nlargest(top_n, "profit").sort_values("profit", ascending=True)
    colors = [ACCENT_COLOR if p >= 0 else WARNING_COLOR for p in df["profit"]]
    fig = go.Figure(go.Bar(
        x=df["profit"],
        y=df["route"],
        orientation="h",
        marker_color=colors,
        text=[f"${v/1e3:.0f}K" for v in df["profit"]],
        textposition="outside",
    ))
    fig.update_layout(
        title="Route Profit Ranking",
        xaxis_title="Profit (USD)",
        height=max(350, top_n * 38),
    )
    return apply_theme(fig)


# ── Load Factor Charts ────────────────────────────────────────────────────────

def load_factor_heatmap(pivot: pd.DataFrame) -> go.Figure:
    if pivot.empty:
        return go.Figure()

    fig = go.Figure(go.Heatmap(
        z=pivot.values,
        x=pivot.columns.tolist(),
        y=pivot.index.tolist(),
        colorscale=[
            [0.0, "#0F1117"],
            [0.3, "#1A1D2E"],
            [0.6, PRIMARY_COLOR],
            [0.8, ACCENT_COLOR],
            [1.0, "#FFD700"],
        ],
        text=[[f"{v:.1%}" if not np.isnan(v) else "" for v in row] for row in pivot.values],
        texttemplate="%{text}",
        textfont=dict(size=9),
        colorbar=dict(title="Load Factor", tickformat=".0%"),
        zmin=0, zmax=1,
        hoverongaps=False,
    ))
    fig.update_layout(
        title="Load Factor Heatmap (Route × Month)",
        xaxis_title="Month",
        yaxis_title="Route",
        height=max(400, len(pivot) * 28),
    )
    return apply_theme(fig)


def load_factor_trend(df: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df["year_month"], y=df["avg_load_factor"],
        mode="lines+markers",
        name="Load Factor",
        line=dict(color=ACCENT_COLOR, width=3, shape="spline"),
        marker=dict(
            size=7, color=ACCENT_COLOR,
            line=dict(width=1.5, color="rgba(255,255,255,0.25)"),
        ),
        fill="tozeroy",
        fillcolor="rgba(0,212,170,0.10)",
        hovertemplate="<b>%{x}</b><br>Load Factor: %{y:.1%}<extra></extra>",
    ))
    fig.add_hline(
        y=0.80, line_dash="dash", line_color=WARNING_COLOR, line_width=1.5,
        annotation_text="80% Target",
        annotation_position="right",
        annotation_font=dict(color=WARNING_COLOR, size=11),
    )
    fig.update_layout(
        title="Monthly Load Factor Trend",
        yaxis=dict(tickformat=".0%", range=[0, 1.05]),
    )
    return apply_theme(fig)


def gauge_chart(value: float, title: str, max_val: float = 1.0) -> go.Figure:
    pct = value / max_val
    color = ACCENT_COLOR if pct >= 0.80 else (WARNING_COLOR if pct < 0.65 else PRIMARY_COLOR)
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=value * 100,
        number=dict(suffix="%", font=dict(size=28, color="white")),
        gauge=dict(
            axis=dict(range=[0, 100], tickcolor="white"),
            bar=dict(color=color),
            bgcolor="rgba(26,29,46,0.8)",
            bordercolor="rgba(255,255,255,0.1)",
            steps=[
                dict(range=[0,  65], color="rgba(255,107,107,0.15)"),
                dict(range=[65, 80], color="rgba(108,99,255,0.15)"),
                dict(range=[80, 100], color="rgba(0,212,170,0.15)"),
            ],
            threshold=dict(line=dict(color=WARNING_COLOR, width=3), thickness=0.75, value=80),
        ),
        title=dict(text=title, font=dict(color="white")),
    ))
    fig.update_layout(height=240, margin=dict(l=20, r=20, t=40, b=20))
    return apply_theme(fig)


# ── Forecasting Charts ────────────────────────────────────────────────────────

def forecast_chart(historical: pd.DataFrame, forecast: pd.DataFrame) -> go.Figure:
    fig = go.Figure()

    # Historical actual line
    fig.add_trace(go.Scatter(
        x=historical["ds"], y=historical["y"],
        mode="lines+markers",
        name="Actual",
        line=dict(color=PRIMARY_COLOR, width=2.5, shape="spline"),
        marker=dict(
            size=6, color=PRIMARY_COLOR,
            line=dict(width=1.5, color="rgba(255,255,255,0.2)"),
        ),
        hovertemplate="<b>%{x|%Y-%m}</b><br>Actual: $%{y:,.0f}<extra></extra>",
    ))

    if not forecast.empty:
        # Confidence interval band
        fig.add_trace(go.Scatter(
            x=pd.concat([forecast["ds"], forecast["ds"][::-1]]),
            y=pd.concat([forecast["yhat_upper"], forecast["yhat_lower"][::-1]]),
            fill="toself",
            fillcolor="rgba(0,212,170,0.10)",
            line=dict(color="rgba(255,255,255,0)"),
            name="80% Confidence Interval",
            showlegend=True,
            hoverinfo="skip",
        ))

        # Forecast line
        fig.add_trace(go.Scatter(
            x=forecast["ds"], y=forecast["yhat"],
            mode="lines+markers",
            name=f"Forecast ({forecast['model'].iloc[0]})",
            line=dict(color=ACCENT_COLOR, width=2.5, dash="dot", shape="spline"),
            marker=dict(
                size=9, symbol="diamond",
                color=ACCENT_COLOR,
                line=dict(width=1.5, color="rgba(255,255,255,0.3)"),
            ),
            hovertemplate="<b>%{x|%Y-%m}</b><br>Forecast: $%{y:,.0f}<extra></extra>",
        ))

    fig.update_layout(
        title="Revenue Forecast",
        xaxis_title="Month",
        yaxis_title="Revenue (USD)",
    )
    return apply_theme(fig)


def decomposition_chart(result) -> go.Figure:
    """Plot seasonal decomposition: trend + seasonal + residual."""
    fig = make_subplots(
        rows=3, cols=1,
        subplot_titles=("Trend", "Seasonal Component", "Residual"),
        shared_xaxes=True,
    )
    fig.add_trace(go.Scatter(x=result.trend.index, y=result.trend,
                             line=dict(color=PRIMARY_COLOR, width=2), name="Trend"), row=1, col=1)
    fig.add_trace(go.Scatter(x=result.seasonal.index, y=result.seasonal,
                             line=dict(color=ACCENT_COLOR, width=2), name="Seasonal"), row=2, col=1)
    fig.add_trace(go.Scatter(x=result.resid.index, y=result.resid,
                             mode="markers", marker=dict(color=WARNING_COLOR, size=4),
                             name="Residual"), row=3, col=1)
    fig.update_layout(title="Seasonal Decomposition", height=550, showlegend=False)
    return apply_theme(fig)
