"""
dashboard/app.py — Ultra-Premium Streamlit Entry Point
$5000 Frontend: Cinematic hero, animated feature cards, neon particles
"""

import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import PAGE_TITLE, PAGE_ICON, LAYOUT, BG_COLOR, CARD_BG, PRIMARY_COLOR, ACCENT_COLOR
from dashboard.components.styles import inject_premium_styles, render_luxury_header

st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout=LAYOUT,
    initial_sidebar_state="expanded",
    menu_items={
        "Get Help":    None,
        "Report a bug": None,
        "About":       "✈️ Airline Revenue Analytics Platform v2.0 — Premium Edition",
    },
)

inject_premium_styles()

# ── Sidebar branding ──────────────────────────────────────────────────────────
with st.sidebar:
    st.html("""
    <div style="text-align:center; padding: 24px 0 16px;">
        <div style="
            font-size: 3rem;
            margin-bottom: 8px;
            filter: drop-shadow(0 0 20px rgba(108,99,255,0.7)) drop-shadow(0 0 40px rgba(0,212,170,0.3));
            animation: cardPulseGlow 3s ease-in-out infinite;
        ">✈️</div>
        <div style="
            font-size: 1.05rem;
            font-weight: 800;
            color: #F0F4FF;
            letter-spacing: 0.04em;
            font-family: 'Space Grotesk', sans-serif;
        ">Airline Revenue</div>
        <div style="
            font-size: 0.65rem;
            color: #6C63FF;
            font-weight: 700;
            letter-spacing: 0.18em;
            text-transform: uppercase;
            margin-top: 4px;
            background: linear-gradient(90deg, #6C63FF, #00D4AA);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        ">Analytics Platform</div>
    </div>
    <div style="height:1px; background:linear-gradient(90deg,transparent,rgba(108,99,255,0.5),rgba(0,212,170,0.3),transparent); margin: 0 0 20px;"></div>
    """)

    st.html("""
    <div style="padding: 0 4px;">
    <div style="font-size:0.7rem; color:#4A5568; text-transform:uppercase; letter-spacing:0.12em; font-weight:700; margin-bottom:12px;">Navigation</div>
    </div>
    """)

    nav_items = [
        ("📊", "Overview",       "KPI summary dashboard"),
        ("💰", "Revenue",        "Deep-dive analytics"),
        ("🗺️", "Routes",         "Profitability ranking"),
        ("💺", "Load Factor",    "Seat occupancy"),
        ("🔮", "Forecasting",    "AI-powered forecast"),
        ("🔍", "Data Explorer",  "Live SQL interface"),
    ]
    for icon, name, desc in nav_items:
        st.html(f"""
        <div style="
            display:flex; align-items:center; gap:10px;
            padding:10px 12px; margin-bottom:4px;
            border-radius:10px;
            border:1px solid rgba(108,99,255,0.08);
            background:rgba(108,99,255,0.04);
            transition:all 0.3s ease;
            cursor:pointer;
        ">
            <span style="font-size:1.1rem;">{icon}</span>
            <div>
                <div style="font-size:0.82rem; font-weight:600; color:#C4B5FD;">{name}</div>
                <div style="font-size:0.68rem; color:#4A5568;">{desc}</div>
            </div>
        </div>
        """)

# ── Hero Landing Section ──────────────────────────────────────────────────────
st.html("""
<div style="
    text-align:center;
    padding: 70px 20px 60px;
    background: linear-gradient(145deg,
        rgba(20,22,48,0.6) 0%,
        rgba(12,14,30,0.4) 50%,
        rgba(8,10,24,0.55) 100%);
    border-radius: 28px;
    border: 1px solid rgba(108,99,255,0.2);
    box-shadow:
        0 20px 80px rgba(0,0,0,0.5),
        0 0 60px rgba(108,99,255,0.06),
        inset 0 1px 0 rgba(255,255,255,0.05);
    backdrop-filter: blur(20px);
    max-width: 900px;
    margin: 32px auto 48px;
    position: relative;
    overflow: hidden;
    animation: cinematicEntrance 0.9s cubic-bezier(0.23, 1, 0.32, 1) forwards;
">
    <!-- Animated top border scan -->
    <div style="
        position:absolute; top:0; left:0; right:0; height:2px;
        background:linear-gradient(90deg,transparent,#6C63FF,#00D4AA,transparent);
        animation: topBarScan 4s linear infinite;
    "></div>

    <!-- Ambient glow orbs -->
    <div style="
        position:absolute; top:-30%; left:-10%; width:50%; height:80%;
        background:radial-gradient(ellipse, rgba(108,99,255,0.08) 0%, transparent 70%);
        pointer-events:none;
    "></div>
    <div style="
        position:absolute; bottom:-20%; right:-10%; width:40%; height:60%;
        background:radial-gradient(ellipse, rgba(0,212,170,0.07) 0%, transparent 70%);
        pointer-events:none;
    "></div>

    <div style="
        font-size: 5rem;
        margin-bottom: 20px;
        filter: drop-shadow(0 0 25px rgba(108,99,255,0.7)) drop-shadow(0 0 50px rgba(0,212,170,0.3));
        animation: cardPulseGlow 3s ease-in-out infinite;
        line-height: 1;
        position:relative; z-index:1;
    ">✈️</div>

    <h1 style="
        font-size: 3.5rem;
        font-weight: 900;
        background: linear-gradient(135deg, #FFFFFF 0%, #C4B5FD 30%, #6C63FF 55%, #00D4AA 80%, #FFFFFF 100%);
        background-size: 200% 200%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0 0 18px;
        letter-spacing: -0.04em;
        line-height: 1.1;
        animation: gradientShift 5s ease infinite;
        font-family: 'Space Grotesk', sans-serif;
        position:relative; z-index:1;
    ">Airline Revenue<br>Analytics</h1>

    <p style="
        font-size: 1.1rem;
        color: #8892A4;
        max-width: 580px;
        margin: 0 auto 28px;
        font-weight: 400;
        line-height: 1.7;
        position:relative; z-index:1;
    ">
        A high-fidelity business intelligence platform engineered for
        revenue managers, data analysts, and boardroom executives.
    </p>

    <div style="
        display: flex;
        justify-content: center;
        gap: 8px;
        flex-wrap: wrap;
        position:relative; z-index:1;
    ">
        <span style="background:rgba(108,99,255,0.15); border:1px solid rgba(108,99,255,0.35); border-radius:20px; padding:5px 14px; font-size:0.75rem; font-weight:700; color:#A78BFA; letter-spacing:0.08em;">⚡ REAL-TIME KPIs</span>
        <span style="background:rgba(0,212,170,0.12); border:1px solid rgba(0,212,170,0.3); border-radius:20px; padding:5px 14px; font-size:0.75rem; font-weight:700; color:#00D4AA; letter-spacing:0.08em;">🗺️ ROUTE MARGINS</span>
        <span style="background:rgba(108,99,255,0.15); border:1px solid rgba(108,99,255,0.35); border-radius:20px; padding:5px 14px; font-size:0.75rem; font-weight:700; color:#A78BFA; letter-spacing:0.08em;">🤖 AI FORECASTING</span>
        <span style="background:rgba(0,212,170,0.12); border:1px solid rgba(0,212,170,0.3); border-radius:20px; padding:5px 14px; font-size:0.75rem; font-weight:700; color:#00D4AA; letter-spacing:0.08em;">💺 SEAT UTILISATION</span>
    </div>
</div>
""")

# ── Feature Cards Row 1 ───────────────────────────────────────────────────────
col1, col2, col3 = st.columns(3)

features_row1 = [
    ("📊", "Revenue Analytics", PRIMARY_COLOR, "rgba(108,99,255,0.15)",
     "RPK, Yield & PRASK calculations with year-over-year comparisons, class-level breakdowns, and trend analysis across 30+ routes."),
    ("🗺️", "Route Intelligence", ACCENT_COLOR, "rgba(0,212,170,0.12)",
     "Profitability ranking, cost vs revenue per route, bubble chart analysis, and top/bottom performer identification."),
    ("🔮", "AI Forecasting", "#A78BFA", "rgba(167,139,250,0.12)",
     "SARIMA & Holt-Winters 6-month revenue forecast with confidence intervals and full seasonal decomposition."),
]

for col, (icon, title, color, bg, desc) in zip([col1, col2, col3], features_row1):
    with col:
        st.html(f"""
        <div class="section-card" style="text-align:center; min-height:200px;">
            <div style="
                display:inline-flex; align-items:center; justify-content:center;
                width:56px; height:56px; border-radius:16px;
                background:{bg}; border:1px solid {color}40;
                font-size:1.8rem; margin-bottom:16px;
                box-shadow: 0 4px 20px {color}20;
                transition: all 0.4s ease;
            ">{icon}</div>
            <div style="font-weight:800; color:#F0F4FF; margin-bottom:10px; font-size:1rem; font-family:'Space Grotesk',sans-serif;">{title}</div>
            <div style="color:#6B7280; font-size:0.85rem; line-height:1.6;">{desc}</div>
            <div style="margin-top:16px; height:2px; background:linear-gradient(90deg,transparent,{color}60,transparent); border-radius:2px;"></div>
        </div>
        """)

st.html("<br>")

col4, col5, col6 = st.columns(3)

features_row2 = [
    ("💺", "Load Factor", "#38BDF8", "rgba(56,189,248,0.12)",
     "Seat utilization heatmaps, peak vs off-peak analysis, occupancy gauges per route, and monthly trend tracking."),
    ("🔍", "Data Explorer", "#FB923C", "rgba(251,146,60,0.12)",
     "Live SQL query interface against the full database with CSV/Excel export, schema browser, and quick query presets."),
    ("📤", "Export & Reports", "#34D399", "rgba(52,211,153,0.12)",
     "Download any dataset as CSV or formatted report, available directly from every dashboard page with one click."),
]

for col, (icon, title, color, bg, desc) in zip([col4, col5, col6], features_row2):
    with col:
        st.html(f"""
        <div class="section-card" style="text-align:center; min-height:200px;">
            <div style="
                display:inline-flex; align-items:center; justify-content:center;
                width:56px; height:56px; border-radius:16px;
                background:{bg}; border:1px solid {color}40;
                font-size:1.8rem; margin-bottom:16px;
                box-shadow: 0 4px 20px {color}20;
                transition: all 0.4s ease;
            ">{icon}</div>
            <div style="font-weight:800; color:#F0F4FF; margin-bottom:10px; font-size:1rem; font-family:'Space Grotesk',sans-serif;">{title}</div>
            <div style="color:#6B7280; font-size:0.85rem; line-height:1.6;">{desc}</div>
            <div style="margin-top:16px; height:2px; background:linear-gradient(90deg,transparent,{color}60,transparent); border-radius:2px;"></div>
        </div>
        """)

# ── CTA Banner ────────────────────────────────────────────────────────────────
st.html("<br>")
st.html("""
<div style="
    text-align:center;
    padding: 32px 24px;
    background: linear-gradient(135deg, rgba(108,99,255,0.1) 0%, rgba(0,212,170,0.07) 100%);
    border: 1px solid rgba(108,99,255,0.22);
    border-radius: 20px;
    backdrop-filter: blur(12px);
    animation: cardPulseGlow 4s ease-in-out infinite;
    max-width: 700px;
    margin: 0 auto;
">
    <div style="font-size:1.5rem; margin-bottom:10px; filter: drop-shadow(0 0 10px rgba(108,99,255,0.5));">👈</div>
    <div style="font-size:1.1rem; font-weight:700; color:#E2E8F0; margin-bottom:6px;">Ready to explore?</div>
    <div style="font-size:0.9rem; color:#6B7280; line-height:1.6;">
        Select a page from the sidebar to begin your analysis.<br>
        Start with <span style="color:#A78BFA; font-weight:600;">Overview</span> for a full KPI summary.
    </div>
</div>
""")
