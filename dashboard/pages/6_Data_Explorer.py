"""
dashboard/pages/6_Data_Explorer.py — Live SQL Query Interface (Ultra-Premium)
"""

import sys
from pathlib import Path
from datetime import datetime

import streamlit as st
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from database.db_connect import execute_query, get_table_info
from config import PRIMARY_COLOR, ACCENT_COLOR, WARNING_COLOR

from dashboard.components.styles import inject_premium_styles, render_luxury_header, render_glass_kpi

st.set_page_config(page_title="Data Explorer · Airline Analytics", page_icon="🔍", layout="wide")
inject_premium_styles()

# Premium code editor styles
st.html("""<style>
@import url('https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;500&display=swap');
textarea {
    font-family: 'Fira Code', 'Cascadia Code', monospace !important;
    font-size: 0.88rem !important;
    background: rgba(6, 8, 20, 0.95) !important;
    color: #E2E8F0 !important;
    border: 1px solid rgba(108,99,255,0.3) !important;
    border-radius: 12px !important;
    line-height: 1.7 !important;
    caret-color: #6C63FF !important;
}
textarea:focus {
    border-color: rgba(108,99,255,0.6) !important;
    box-shadow: 0 0 0 3px rgba(108,99,255,0.12), 0 4px 30px rgba(0,0,0,0.3) !important;
    outline: none !important;
}
</style>""")

# ── Sidebar: schema browser ───────────────────────────────────────────────────
with st.sidebar:
    st.html("""
    <div style="text-align:center; padding:16px 0 8px;">
        <div style="font-size:0.65rem; color:#4A5568; text-transform:uppercase; letter-spacing:0.15em; font-weight:700;">Current Page</div>
        <div style="font-size:1.3rem; font-weight:800; color:#C4B5FD; margin-top:4px; font-family:'Space Grotesk',sans-serif;">🔍 Data Explorer</div>
    </div>
    <div style="height:1px; background:linear-gradient(90deg,transparent,rgba(108,99,255,0.3),transparent); margin:12px 0 16px;"></div>
    """)

    st.html("""
    <div style="font-size:0.65rem; color:#4A5568; text-transform:uppercase; letter-spacing:0.12em; font-weight:700; margin-bottom:10px;">
        🗄️ Schema Browser
    </div>
    """)

    tables_df = get_table_info()
    tables    = tables_df["name"].tolist() if not tables_df.empty else []

    for tbl in tables:
        with st.expander(f"📋 {tbl}"):
            try:
                schema = execute_query(f"PRAGMA table_info({tbl})")
                for _, row in schema.iterrows():
                    pk_badge = " 🔑" if row.get("pk", 0) else ""
                    st.html(f"`{row['name']}` — *{row['type']}*{pk_badge}")
            except Exception as e:
                st.error(str(e))

    st.markdown("""
    <div style="height:1px; background:linear-gradient(90deg,transparent,rgba(108,99,255,0.3),transparent); margin:16px 0;"></div>
    <div style="font-size:0.65rem; color:#4A5568; text-transform:uppercase; letter-spacing:0.12em; font-weight:700; margin-bottom:10px;">
        💡 Quick Queries
    </div>
    """)

QUICK_QUERIES = {
    "Total revenue by month": """SELECT year_month, SUM(total_revenue) AS revenue,
    SUM(total_bookings) AS bookings, AVG(load_factor) AS avg_load_factor
FROM revenue_summary
GROUP BY year_month
ORDER BY year_month;""",

    "Top 10 routes by revenue": """SELECT r.origin || ' → ' || r.destination AS route,
    SUM(rs.total_revenue) AS revenue,
    AVG(rs.load_factor) AS avg_load_factor,
    SUM(rs.total_bookings) AS bookings
FROM revenue_summary rs
JOIN routes r ON rs.route_id = r.route_id
GROUP BY rs.route_id
ORDER BY revenue DESC
LIMIT 10;""",

    "Revenue by airline & class": """SELECT airline, booking_class,
    SUM(total_revenue) AS revenue,
    AVG(avg_fare) AS avg_fare,
    SUM(total_bookings) AS bookings
FROM revenue_summary
GROUP BY airline, booking_class
ORDER BY airline, booking_class;""",

    "Monthly load factor trend": """SELECT year_month, AVG(load_factor) AS avg_load_factor,
    SUM(total_bookings) AS bookings,
    SUM(total_seats) AS total_seats
FROM revenue_summary
GROUP BY year_month
ORDER BY year_month;""",

    "Booking window analysis": """SELECT
    CAST(julianday(f.flight_date) - julianday(b.booking_date) AS INTEGER) AS days_before,
    b.booking_class, AVG(b.fare_usd) AS avg_fare, COUNT(*) AS bookings
FROM bookings b
JOIN flights f ON b.flight_id = f.flight_id
WHERE f.status != 'Cancelled'
  AND days_before BETWEEN 0 AND 120
GROUP BY days_before, b.booking_class
ORDER BY days_before;""",

    "Flight status breakdown": """SELECT airline, status, COUNT(*) AS flights,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (PARTITION BY airline), 1) AS pct
FROM flights
GROUP BY airline, status
ORDER BY airline, status;""",
}

for label in QUICK_QUERIES:
    if st.sidebar.button(label, key=f"qq_{label}", use_container_width=True):
        st.session_state["sql_query"] = QUICK_QUERIES[label]

# ── Main area ─────────────────────────────────────────────────────────────────
render_luxury_header(
    "🔍",
    "Data Explorer",
    "Run SQL queries directly against the airline database"
)

# SQL editor label
st.html("""
<div style="
    display:flex; align-items:center; justify-content:space-between;
    margin-bottom:10px;
">
    <div style="font-size:0.75rem; color:#6C63FF; text-transform:uppercase; letter-spacing:0.12em; font-weight:700;">
        ✏️ SQL Query Editor
    </div>
    <div style="
        display:inline-flex; align-items:center; gap:6px;
        background:rgba(0,212,170,0.08); border:1px solid rgba(0,212,170,0.2);
        border-radius:16px; padding:4px 12px;
        font-size:0.7rem; color:#00D4AA; font-weight:600;
    ">
        ⚡ SQLite · Read-only
    </div>
</div>
""")

if "sql_query" not in st.session_state:
    st.session_state["sql_query"] = QUICK_QUERIES["Total revenue by month"]
if "query_result" not in st.session_state:
    st.session_state["query_result"] = None
if "query_error" not in st.session_state:
    st.session_state["query_error"] = None
if "query_time_ms" not in st.session_state:
    st.session_state["query_time_ms"] = None

sql_input = st.text_area(
    label="Enter SQL query",
    value=st.session_state["sql_query"],
    height=190,
    key="sql_editor",
    label_visibility="collapsed",
    placeholder="SELECT * FROM routes LIMIT 10",
)

col_run, col_clear, col_limit = st.columns([1, 1, 3])
with col_run:
    run_btn = st.button("▶️ Run Query", type="primary", use_container_width=True)
with col_clear:
    if st.button("🗑️ Clear", use_container_width=True):
        st.session_state["sql_query"] = ""
        st.session_state["query_result"] = None
        st.rerun()
with col_limit:
    row_limit = st.number_input("Max rows", min_value=10, max_value=10000, value=500, step=100)

# Execute query
if run_btn and sql_input.strip():
    st.session_state["sql_query"] = sql_input
    clean = sql_input.strip().upper()
    if not clean.startswith("SELECT") and not clean.startswith("WITH") and not clean.startswith("PRAGMA"):
        st.session_state["query_error"] = "⛔ Only SELECT / WITH / PRAGMA statements are allowed."
        st.session_state["query_result"] = None
    else:
        try:
            import time
            t0 = time.time()
            limited_sql = f"SELECT * FROM ({sql_input.rstrip(';')}) LIMIT {row_limit}"
            result = execute_query(limited_sql)
            elapsed = (time.time() - t0) * 1000
            st.session_state["query_result"]  = result
            st.session_state["query_error"]   = None
            st.session_state["query_time_ms"] = elapsed
        except Exception as e:
            st.session_state["query_error"]  = f"❌ SQL Error: {e}"
            st.session_state["query_result"] = None

st.html("""
<div style="height:1px; background:linear-gradient(90deg,transparent,rgba(108,99,255,0.3),transparent); margin:20px 0 16px;"></div>
""")

# Results
if st.session_state["query_error"]:
    st.error(st.session_state["query_error"])

elif st.session_state["query_result"] is not None:
    result = st.session_state["query_result"]
    ms     = st.session_state["query_time_ms"] or 0

    # Stats bar
    col_a, col_b, col_c = st.columns(3)
    with col_a:
        render_glass_kpi("📋", "Rows Returned", f"{len(result):,}", "Total dataset rows")
    with col_b:
        render_glass_kpi("📊", "Columns", str(len(result.columns)), "Number of return columns")
    with col_c:
        speed_icon = "⚡" if ms < 100 else ("✅" if ms < 500 else "⏳")
        render_glass_kpi(speed_icon, "Query Time", f"{ms:.0f} ms", "SQLite execution time")

    st.html("""
    <div style="font-size:0.75rem; color:#6C63FF; text-transform:uppercase; letter-spacing:0.12em; font-weight:700; margin:20px 0 10px;">
        📊 Results
    </div>
    """)
    tab_table, tab_chart = st.tabs(["📋 Table", "📈 Quick Chart"])

    with tab_table:
        st.dataframe(result, use_container_width=True, height=420)
        col_d1, col_d2 = st.columns(2)
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        with col_d1:
            csv = result.to_csv(index=False).encode("utf-8")
            st.download_button("⬇️ Download CSV", csv, f"query_result_{ts}.csv", "text/csv")
        with col_d2:
            try:
                import io
                buf = io.BytesIO()
                result.to_excel(buf, index=False, engine="openpyxl")
                st.download_button("⬇️ Download Excel", buf.getvalue(),
                                   f"query_result_{ts}.xlsx",
                                   "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
            except Exception:
                pass

    with tab_chart:
        numeric_cols = result.select_dtypes(include="number").columns.tolist()
        str_cols     = result.select_dtypes(exclude="number").columns.tolist()

        if numeric_cols and str_cols:
            import plotly.express as px
            x_col = st.selectbox("X axis (category)", str_cols)
            y_col = st.selectbox("Y axis (numeric)", numeric_cols)
            chart_type = st.radio("Chart type", ["Bar", "Line", "Scatter"], horizontal=True)

            if chart_type == "Bar":
                fig = px.bar(result, x=x_col, y=y_col, color_discrete_sequence=[PRIMARY_COLOR])
                fig.update_traces(marker_line_color="rgba(255,255,255,0.1)", marker_line_width=1)
            elif chart_type == "Line":
                fig = px.line(result, x=x_col, y=y_col, color_discrete_sequence=[ACCENT_COLOR])
                fig.update_traces(line=dict(width=2.5))
            else:
                fig = px.scatter(result, x=x_col, y=y_col, color_discrete_sequence=[WARNING_COLOR])
                fig.update_traces(marker=dict(size=8, line=dict(width=1, color="rgba(255,255,255,0.2)")))

            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(13,15,30,0.5)",
                font=dict(family="Space Grotesk, Inter, sans-serif", color="#CBD5E0"),
                legend=dict(bgcolor="rgba(10,12,28,0.8)", bordercolor="rgba(108,99,255,0.2)", borderwidth=1),
            )
            fig.update_xaxes(gridcolor="rgba(108,99,255,0.07)")
            fig.update_yaxes(gridcolor="rgba(108,99,255,0.07)")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.html("""
            <div style="
                text-align:center; padding:40px 20px;
                background:rgba(108,99,255,0.05);
                border:1px dashed rgba(108,99,255,0.2);
                border-radius:14px; color:#4A5568;
            ">
                <div style="font-size:2rem; margin-bottom:10px;">📊</div>
                <div style="font-weight:600; color:#718096;">Select a query with both numeric and text columns to auto-chart.</div>
            </div>
            """)

else:
    st.html("""
    <div style="
        text-align:center;
        padding: 70px 20px;
        background: linear-gradient(145deg, rgba(12,14,30,0.6), rgba(8,10,22,0.4));
        border: 1px dashed rgba(108,99,255,0.2);
        border-radius: 20px;
        backdrop-filter: blur(8px);
        margin-top: 16px;
    ">
        <div style="
            font-size:3.5rem; margin-bottom:20px;
            filter: drop-shadow(0 0 20px rgba(108,99,255,0.4));
            animation: cardPulseGlow 3s ease-in-out infinite;
        ">🔍</div>
        <div style="font-size:1.2rem; font-weight:700; color:#E2E8F0; margin-bottom:8px; font-family:'Space Grotesk',sans-serif;">
            Ready to query
        </div>
        <div style="font-size:0.9rem; color:#4A5568; line-height:1.6;">
            Use the <span style="color:#A78BFA; font-weight:600;">Quick Queries</span> in the sidebar<br>
            or write your own SQL in the editor above.
        </div>
    </div>
    """)
