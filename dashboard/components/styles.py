"""
dashboard/components/styles.py — Ultra-Premium Luxury CSS Injector
$5000 Frontend Overhaul: Cinematic animations, particle glows, shimmer effects, 
neon accents, glassmorphism 2.0, and world-class micro-interactions.
"""

import streamlit as st
from config import PRIMARY_COLOR, ACCENT_COLOR, CARD_BG


def inject_premium_styles():
    """Injects ultra-luxury, cinematic stylesheet with particle effects and animations."""

    st.html(f"""
    <style>
    /* ═══════════════════════════════════════════════════════════════════════════
       FONTS & ROOT VARIABLES
    ═══════════════════════════════════════════════════════════════════════════ */
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:ital,wght@0,200;0,300;0,400;0,500;0,600;0,700;0,800;1,300&family=Inter:wght@300;400;500;600;700&family=Space+Grotesk:wght@300;400;500;600;700&display=swap');

    :root {{
        --primary:      #6C63FF;
        --primary-glow: rgba(108,99,255,0.45);
        --accent:       #00D4AA;
        --accent-glow:  rgba(0,212,170,0.4);
        --danger:       #FF6B6B;
        --gold:         #FFD700;
        --gold-glow:    rgba(255,215,0,0.3);
        --bg-deep:      #04050e;
        --bg-card:      #0d0f1e;
        --bg-glass:     rgba(13,15,30,0.65);
        --border-glow:  rgba(108,99,255,0.25);
        --text-primary: #F0F4FF;
        --text-muted:   #8892A4;
        --transition-luxury: all 0.45s cubic-bezier(0.23, 1, 0.32, 1);
    }}

    html, body, [class*="css"] {{
        font-family: 'Plus Jakarta Sans', 'Space Grotesk', 'Inter', sans-serif !important;
        -webkit-font-smoothing: antialiased;
        text-rendering: optimizeLegibility;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       ANIMATED DEEP SPACE BACKGROUND
    ═══════════════════════════════════════════════════════════════════════════ */
    @keyframes nebulaDrift {{
        0%   {{ background-position: 0% 0%, 100% 100%, 50% 50%; }}
        33%  {{ background-position: 30% 70%, 70% 30%, 80% 20%; }}
        66%  {{ background-position: 70% 30%, 20% 80%, 10% 90%; }}
        100% {{ background-position: 0% 0%, 100% 100%, 50% 50%; }}
    }}

    @keyframes starTwinkle {{
        0%, 100% {{ opacity: 0.15; }}
        50%       {{ opacity: 0.55; }}
    }}

    .stApp {{
        background:
            radial-gradient(ellipse 80% 60% at 15% 15%, rgba(108,99,255,0.12) 0%, transparent 60%),
            radial-gradient(ellipse 70% 50% at 85% 85%, rgba(0,212,170,0.10) 0%, transparent 60%),
            radial-gradient(ellipse 60% 40% at 50% 5%,  rgba(108,99,255,0.07) 0%, transparent 50%),
            radial-gradient(ellipse 90% 90% at 50% 50%, rgba(4,5,14,1) 0%, #020308 100%) !important;
        background-size: 200% 200%, 180% 180%, 160% 160%, 100% 100% !important;
        animation: nebulaDrift 30s ease-in-out infinite !important;
        min-height: 100vh !important;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       CINEMATIC PAGE ENTRANCE — staggered fade + slide
    ═══════════════════════════════════════════════════════════════════════════ */
    @keyframes cinematicEntrance {{
        0%   {{ opacity: 0; transform: translateY(28px) scale(0.98); filter: blur(4px); }}
        60%  {{ filter: blur(0px); }}
        100% {{ opacity: 1; transform: translateY(0)  scale(1);    filter: blur(0px); }}
    }}

    @keyframes slideInLeft {{
        0%   {{ opacity: 0; transform: translateX(-40px); }}
        100% {{ opacity: 1; transform: translateX(0); }}
    }}

    @keyframes slideInRight {{
        0%   {{ opacity: 0; transform: translateX(40px); }}
        100% {{ opacity: 1; transform: translateX(0); }}
    }}

    @keyframes fadeUp {{
        0%   {{ opacity: 0; transform: translateY(20px); }}
        100% {{ opacity: 1; transform: translateY(0); }}
    }}

    .stMainBlocksContainer,
    .stMainContainer,
    .main .block-container {{
        animation: cinematicEntrance 0.85s cubic-bezier(0.23, 1, 0.32, 1) forwards !important;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       ULTRA-PREMIUM GLASSMORPHIC SIDEBAR
    ═══════════════════════════════════════════════════════════════════════════ */
    @keyframes sidebarGlow {{
        0%, 100% {{ border-right-color: rgba(108,99,255,0.15); box-shadow: 4px 0 40px rgba(108,99,255,0.05); }}
        50%       {{ border-right-color: rgba(108,99,255,0.30); box-shadow: 4px 0 60px rgba(108,99,255,0.12); }}
    }}

    section[data-testid="stSidebar"] {{
        background: linear-gradient(180deg, rgba(8,9,22,0.97) 0%, rgba(6,7,18,0.99) 100%) !important;
        backdrop-filter: blur(30px) saturate(180%) !important;
        -webkit-backdrop-filter: blur(30px) saturate(180%) !important;
        border-right: 1px solid rgba(108,99,255,0.2) !important;
        animation: sidebarGlow 4s ease-in-out infinite !important;
    }}

    section[data-testid="stSidebar"] > div:first-child {{
        padding-top: 1.5rem !important;
    }}

    /* Sidebar nav items */
    section[data-testid="stSidebar"] .stRadio label,
    section[data-testid="stSidebar"] a {{
        transition: all 0.3s ease !important;
        border-radius: 8px !important;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       SHIMMER LOADING ANIMATION
    ═══════════════════════════════════════════════════════════════════════════ */
    @keyframes shimmer {{
        0%   {{ background-position: -500px 0; }}
        100% {{ background-position: 500px 0; }}
    }}

    @keyframes shimmerBorder {{
        0%   {{ background-position: 0% 50%; }}
        50%  {{ background-position: 100% 50%; }}
        100% {{ background-position: 0% 50%; }}
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       SECTION CARDS — Floating Glassmorphic Panels
    ═══════════════════════════════════════════════════════════════════════════ */
    @keyframes cardFloat {{
        0%, 100% {{ transform: translateY(0px);   box-shadow: 0 8px 32px rgba(0,0,0,0.4), 0 0 0 1px rgba(108,99,255,0.10); }}
        50%       {{ transform: translateY(-3px); box-shadow: 0 16px 48px rgba(0,0,0,0.5), 0 0 20px rgba(108,99,255,0.10); }}
    }}

    .section-card {{
        background: linear-gradient(145deg,
            rgba(20,22,42,0.75) 0%,
            rgba(13,15,30,0.55) 50%,
            rgba(10,12,25,0.65) 100%) !important;
        border: 1px solid rgba(108, 99, 255, 0.18) !important;
        border-radius: 20px !important;
        padding: 28px 24px;
        margin: 12px 0;
        backdrop-filter: blur(20px) saturate(140%) !important;
        -webkit-backdrop-filter: blur(20px) saturate(140%) !important;
        position: relative;
        overflow: hidden;
        transition: var(--transition-luxury) !important;
        cursor: default;
    }}

    /* Animated gradient top edge */
    .section-card::before {{
        content: "";
        position: absolute;
        top: 0; left: -100%; right: 0;
        height: 2px;
        background: linear-gradient(90deg,
            transparent 0%,
            var(--primary) 30%,
            var(--accent) 60%,
            transparent 100%);
        background-size: 200% 100%;
        animation: shimmerBorder 3s linear infinite;
        opacity: 0;
        transition: opacity 0.4s ease;
    }}

    /* Glow orb on hover */
    .section-card::after {{
        content: "";
        position: absolute;
        top: -50%; left: -50%;
        width: 200%; height: 200%;
        background: radial-gradient(ellipse at center,
            rgba(108,99,255,0.06) 0%, transparent 70%);
        opacity: 0;
        transition: opacity 0.5s ease;
        pointer-events: none;
    }}

    .section-card:hover {{
        transform: translateY(-6px) scale(1.01) !important;
        border-color: rgba(108, 99, 255, 0.45) !important;
        box-shadow:
            0 20px 60px rgba(0,0,0,0.5),
            0 0 30px rgba(108,99,255,0.15),
            inset 0 1px 0 rgba(255,255,255,0.06) !important;
    }}

    .section-card:hover::before {{ opacity: 1; }}
    .section-card:hover::after  {{ opacity: 1; }}

    /* ═══════════════════════════════════════════════════════════════════════════
       NATIVE METRIC CARDS (st.metric)
    ═══════════════════════════════════════════════════════════════════════════ */
    [data-testid="stMetric"] {{
        background: linear-gradient(145deg,
            rgba(22,25,48,0.80) 0%,
            rgba(14,16,35,0.60) 100%) !important;
        border: 1px solid rgba(108,99,255,0.22) !important;
        border-radius: 18px !important;
        padding: 20px 24px !important;
        backdrop-filter: blur(16px) !important;
        box-shadow: 0 4px 24px rgba(0,0,0,0.3), inset 0 1px 0 rgba(255,255,255,0.04) !important;
        transition: var(--transition-luxury) !important;
        position: relative;
        overflow: hidden;
    }}

    [data-testid="stMetric"]::before {{
        content: "";
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 2px;
        background: linear-gradient(90deg, var(--primary), var(--accent));
        opacity: 0.7;
    }}

    [data-testid="stMetric"]:hover {{
        transform: translateY(-4px) scale(1.01) !important;
        border-color: rgba(108,99,255,0.5) !important;
        box-shadow:
            0 16px 48px rgba(0,0,0,0.4),
            0 0 30px rgba(108,99,255,0.2),
            inset 0 1px 0 rgba(255,255,255,0.06) !important;
    }}

    [data-testid="stMetricValue"] {{
        color: #F0F4FF !important;
        font-weight: 800 !important;
        font-family: 'Space Grotesk', sans-serif !important;
    }}

    [data-testid="stMetricDelta"] {{
        font-weight: 600 !important;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       PREMIUM TYPOGRAPHY
    ═══════════════════════════════════════════════════════════════════════════ */
    @keyframes gradientShift {{
        0%   {{ background-position: 0% 50%; }}
        50%  {{ background-position: 100% 50%; }}
        100% {{ background-position: 0% 50%; }}
    }}

    h1 {{
        background: linear-gradient(135deg, #FFFFFF 0%, #C4B5FD 35%, #00D4AA 70%, #FFFFFF 100%);
        background-size: 200% 200%;
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
        background-clip: text !important;
        font-weight: 800 !important;
        letter-spacing: -0.03em !important;
        animation: gradientShift 6s ease infinite;
    }}

    h2 {{
        color: #E2E8F0 !important;
        font-weight: 700 !important;
        letter-spacing: -0.02em !important;
    }}

    h3 {{
        color: #CBD5E0 !important;
        font-weight: 600 !important;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       LUXURY BUTTONS with Holographic Sheen
    ═══════════════════════════════════════════════════════════════════════════ */
    @keyframes buttonPulse {{
        0%, 100% {{ box-shadow: 0 4px 20px rgba(108,99,255,0.35); }}
        50%       {{ box-shadow: 0 6px 30px rgba(108,99,255,0.55), 0 0 15px rgba(0,212,170,0.2); }}
    }}

    .stButton > button {{
        background: linear-gradient(135deg, #6C63FF 0%, #8B7CF8 40%, #00D4AA 100%) !important;
        background-size: 200% 200% !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 12px 28px !important;
        font-weight: 700 !important;
        font-size: 0.9rem !important;
        letter-spacing: 0.04em !important;
        transition: var(--transition-luxury) !important;
        animation: buttonPulse 3s ease infinite !important;
        position: relative !important;
        overflow: hidden !important;
    }}

    .stButton > button::before {{
        content: "";
        position: absolute;
        top: 0; left: -100%;
        width: 100%; height: 100%;
        background: linear-gradient(90deg,
            transparent, rgba(255,255,255,0.25), transparent);
        transition: left 0.6s ease;
    }}

    .stButton > button:hover::before {{
        left: 100%;
    }}

    .stButton > button:hover {{
        transform: translateY(-3px) scale(1.03) !important;
        box-shadow: 0 12px 35px rgba(108,99,255,0.55), 0 0 20px rgba(0,212,170,0.25) !important;
        background-position: 100% 0 !important;
    }}

    .stButton > button:active {{
        transform: translateY(-1px) scale(1.01) !important;
        transition: all 0.1s ease !important;
    }}

    /* Download buttons */
    .stDownloadButton > button {{
        background: linear-gradient(135deg, rgba(0,212,170,0.2) 0%, rgba(0,212,170,0.1) 100%) !important;
        border: 1px solid rgba(0,212,170,0.4) !important;
        color: #00D4AA !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        transition: var(--transition-luxury) !important;
    }}

    .stDownloadButton > button:hover {{
        background: linear-gradient(135deg, rgba(0,212,170,0.35) 0%, rgba(0,212,170,0.2) 100%) !important;
        border-color: rgba(0,212,170,0.7) !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 25px rgba(0,212,170,0.25) !important;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       SLEEK FORM CONTROLS
    ═══════════════════════════════════════════════════════════════════════════ */
    .stSelectbox > div > div,
    .stMultiSelect > div > div,
    .stDateInput > div > div,
    .stTextInput > div > div {{
        background: rgba(12, 14, 28, 0.85) !important;
        border: 1px solid rgba(108,99,255,0.25) !important;
        border-radius: 12px !important;
        color: #E2E8F0 !important;
        transition: all 0.3s ease !important;
        backdrop-filter: blur(8px) !important;
    }}

    .stSelectbox > div > div:hover,
    .stMultiSelect > div > div:hover,
    .stTextInput > div > div:focus-within {{
        border-color: rgba(108,99,255,0.55) !important;
        box-shadow: 0 0 0 3px rgba(108,99,255,0.12), 0 4px 20px rgba(0,0,0,0.2) !important;
    }}

    /* Slider */
    .stSlider [data-testid="stTickBar"] + div div[role="slider"] {{
        background: linear-gradient(135deg, var(--primary), var(--accent)) !important;
        box-shadow: 0 0 12px var(--primary-glow) !important;
        border: 2px solid rgba(255,255,255,0.2) !important;
    }}

    .stSlider [data-testid="stTickBar"] + div div[data-testid="stThumbValue"] {{
        color: var(--primary) !important;
        font-weight: 700 !important;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       TABS — Liquid Selection Indicator
    ═══════════════════════════════════════════════════════════════════════════ */
    .stTabs [data-baseweb="tab-list"] {{
        background: rgba(10, 12, 28, 0.75) !important;
        border-radius: 14px !important;
        padding: 6px !important;
        border: 1px solid rgba(108, 99, 255, 0.18) !important;
        backdrop-filter: blur(12px) !important;
        gap: 4px !important;
    }}

    .stTabs [data-baseweb="tab"] {{
        border-radius: 10px !important;
        color: #718096 !important;
        font-weight: 600 !important;
        font-size: 0.875rem !important;
        padding: 10px 22px !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        letter-spacing: 0.02em;
        border: none !important;
    }}

    .stTabs [data-baseweb="tab"]:hover {{
        color: #A0AEC0 !important;
        background: rgba(108,99,255,0.08) !important;
    }}

    .stTabs [aria-selected="true"] {{
        background: linear-gradient(135deg, {PRIMARY_COLOR} 0%, #8B7CF8 50%, #7C6EF8 100%) !important;
        color: white !important;
        box-shadow: 0 4px 20px rgba(108,99,255,0.4), 0 0 10px rgba(108,99,255,0.2) !important;
        font-weight: 700 !important;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       DATA TABLE — Dark Glass
    ═══════════════════════════════════════════════════════════════════════════ */
    [data-testid="stDataFrame"] {{
        border: 1px solid rgba(108,99,255,0.18) !important;
        border-radius: 16px !important;
        overflow: hidden !important;
        backdrop-filter: blur(8px) !important;
    }}

    [data-testid="stDataFrame"] table {{
        background: rgba(10,12,28,0.8) !important;
    }}

    [data-testid="stDataFrame"] th {{
        background: linear-gradient(135deg, rgba(108,99,255,0.25), rgba(0,212,170,0.15)) !important;
        color: #E2E8F0 !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
        font-size: 0.72rem !important;
        letter-spacing: 0.08em !important;
        border-bottom: 1px solid rgba(108,99,255,0.2) !important;
        padding: 14px 16px !important;
    }}

    [data-testid="stDataFrame"] td {{
        background: transparent !important;
        color: #CBD5E0 !important;
        border-bottom: 1px solid rgba(108,99,255,0.08) !important;
        padding: 12px 16px !important;
        transition: background 0.2s ease !important;
    }}

    [data-testid="stDataFrame"] tr:hover td {{
        background: rgba(108,99,255,0.06) !important;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       ALERTS & CALLOUTS
    ═══════════════════════════════════════════════════════════════════════════ */
    .stAlert {{
        border-radius: 14px !important;
        backdrop-filter: blur(8px) !important;
    }}

    .stInfo {{
        background: rgba(108,99,255,0.08) !important;
        border: 1px solid rgba(108,99,255,0.25) !important;
        border-radius: 14px !important;
        color: #C4B5FD !important;
    }}

    .stWarning {{
        background: rgba(255,215,0,0.08) !important;
        border: 1px solid rgba(255,215,0,0.25) !important;
        border-radius: 14px !important;
    }}

    .stError {{
        background: rgba(255,107,107,0.08) !important;
        border: 1px solid rgba(255,107,107,0.25) !important;
        border-radius: 14px !important;
    }}

    .stSuccess {{
        background: rgba(0,212,170,0.08) !important;
        border: 1px solid rgba(0,212,170,0.25) !important;
        border-radius: 14px !important;
        color: #00D4AA !important;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       SPINNER / LOADER
    ═══════════════════════════════════════════════════════════════════════════ */
    @keyframes spinnerGlow {{
        0%   {{ border-top-color: var(--primary); box-shadow: 0 0 10px var(--primary-glow); }}
        50%  {{ border-top-color: var(--accent);  box-shadow: 0 0 15px var(--accent-glow); }}
        100% {{ border-top-color: var(--primary); box-shadow: 0 0 10px var(--primary-glow); }}
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       PLOTLY CHART CONTAINERS
    ═══════════════════════════════════════════════════════════════════════════ */
    [data-testid="stPlotlyChart"] {{
        border-radius: 18px !important;
        overflow: hidden !important;
        border: 1px solid rgba(108,99,255,0.12) !important;
        transition: var(--transition-luxury) !important;
        background: rgba(8,10,22,0.4) !important;
    }}

    [data-testid="stPlotlyChart"]:hover {{
        border-color: rgba(108,99,255,0.30) !important;
        box-shadow: 0 12px 40px rgba(0,0,0,0.4), 0 0 20px rgba(108,99,255,0.08) !important;
        transform: translateY(-2px) !important;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       HORIZONTAL DIVIDERS
    ═══════════════════════════════════════════════════════════════════════════ */
    hr {{
        border: none !important;
        height: 1px !important;
        background: linear-gradient(90deg,
            transparent 0%,
            rgba(108,99,255,0.4) 30%,
            rgba(0,212,170,0.4) 70%,
            transparent 100%) !important;
        margin: 20px 0 !important;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       CUSTOM SCROLLBAR — Premium Dark
    ═══════════════════════════════════════════════════════════════════════════ */
    ::-webkit-scrollbar {{ width: 7px; height: 7px; }}
    ::-webkit-scrollbar-track {{
        background: rgba(4,5,14,0.8);
        border-radius: 4px;
    }}
    ::-webkit-scrollbar-thumb {{
        background: linear-gradient(180deg, rgba(108,99,255,0.4), rgba(0,212,170,0.3));
        border-radius: 4px;
        border: 1px solid rgba(108,99,255,0.1);
    }}
    ::-webkit-scrollbar-thumb:hover {{
        background: linear-gradient(180deg, rgba(108,99,255,0.7), rgba(0,212,170,0.5));
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       GLASSMORPHIC KPI CARDS v2 — The Crown Jewel
    ═══════════════════════════════════════════════════════════════════════════ */
    @keyframes kpiEntrance {{
        0%   {{ opacity: 0; transform: translateY(30px) scale(0.95); }}
        100% {{ opacity: 1; transform: translateY(0)   scale(1);    }}
    }}

    @keyframes numberCount {{
        0%   {{ opacity: 0; transform: scale(0.7); }}
        100% {{ opacity: 1; transform: scale(1); }}
    }}

    @keyframes topBarScan {{
        0%   {{ background-position: -200% 0; }}
        100% {{ background-position: 200% 0; }}
    }}

    @keyframes cardPulseGlow {{
        0%, 100% {{ box-shadow: 0 6px 30px rgba(0,0,0,0.4), 0 0 0 1px rgba(108,99,255,0.15); }}
        50%       {{ box-shadow: 0 10px 45px rgba(0,0,0,0.5), 0 0 25px rgba(108,99,255,0.12); }}
    }}

    .glass-kpi-card {{
        background: linear-gradient(145deg,
            rgba(18,21,46,0.85) 0%,
            rgba(12,14,32,0.70) 40%,
            rgba(8,10,26,0.80) 100%);
        border: 1px solid rgba(108, 99, 255, 0.22);
        border-radius: 20px;
        padding: 22px 20px;
        color: #E2E8F0;
        transition: var(--transition-luxury);
        animation: kpiEntrance 0.7s cubic-bezier(0.23, 1, 0.32, 1) forwards, cardPulseGlow 4s ease-in-out infinite;
        backdrop-filter: blur(20px) saturate(150%);
        -webkit-backdrop-filter: blur(20px) saturate(150%);
        position: relative;
        overflow: hidden;
        margin-bottom: 14px;
        cursor: default;
    }}

    /* Animated scan line at top */
    .glass-kpi-card::before {{
        content: "";
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 2px;
        background: linear-gradient(90deg,
            transparent 0%,
            rgba(108,99,255,0.8) 20%,
            rgba(0,212,170,1) 50%,
            rgba(108,99,255,0.8) 80%,
            transparent 100%);
        background-size: 200% 100%;
        animation: topBarScan 4s linear infinite;
    }}

    /* Interior ambient glow */
    .glass-kpi-card::after {{
        content: "";
        position: absolute;
        bottom: -40%; right: -20%;
        width: 80%; height: 80%;
        background: radial-gradient(ellipse,
            rgba(108,99,255,0.08) 0%, transparent 70%);
        pointer-events: none;
        transition: opacity 0.5s ease;
        opacity: 0.6;
    }}

    .glass-kpi-card:hover {{
        transform: translateY(-8px) scale(1.025) rotateX(1deg);
        border-color: rgba(108, 99, 255, 0.55);
        box-shadow:
            0 24px 60px rgba(0,0,0,0.55),
            0 0 40px rgba(108,99,255,0.18),
            0 0 80px rgba(0,212,170,0.06),
            inset 0 1px 0 rgba(255,255,255,0.07);
    }}

    .glass-kpi-card:hover::after {{ opacity: 1; }}

    .kpi-header {{
        display: flex;
        align-items: center;
        gap: 10px;
        margin-bottom: 4px;
    }}

    .kpi-icon-container {{
        font-size: 1.4rem;
        filter: drop-shadow(0 0 8px rgba(108,99,255,0.5));
        transition: all 0.4s ease;
    }}

    .glass-kpi-card:hover .kpi-icon-container {{
        transform: scale(1.25) rotate(-5deg);
        filter: drop-shadow(0 0 14px rgba(0,212,170,0.7));
    }}

    .kpi-title-text {{
        font-size: 0.7rem;
        font-weight: 700;
        color: #718096;
        text-transform: uppercase;
        letter-spacing: 0.12em;
        font-family: 'Space Grotesk', sans-serif;
    }}

    .kpi-value-text {{
        font-size: 2rem;
        font-weight: 800;
        margin: 14px 0 6px 0;
        background: linear-gradient(135deg, #FFFFFF 0%, #C4B5FD 60%, #E2E8F0 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-family: 'Space Grotesk', sans-serif;
        letter-spacing: -0.02em;
        animation: numberCount 0.6s cubic-bezier(0.23, 1, 0.32, 1) forwards;
    }}

    .glass-kpi-card:hover .kpi-value-text {{
        background: linear-gradient(135deg, #FFFFFF 0%, #A78BFA 40%, #00D4AA 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}

    .kpi-desc-text {{
        font-size: 0.72rem;
        color: #4A5568;
        font-weight: 500;
        letter-spacing: 0.01em;
    }}

    /* Accent bar below value */
    .kpi-accent-bar {{
        width: 32px;
        height: 2px;
        background: linear-gradient(90deg, var(--primary), var(--accent));
        border-radius: 2px;
        margin: 8px 0;
        transition: width 0.4s ease;
    }}

    .glass-kpi-card:hover .kpi-accent-bar {{
        width: 60px;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       DASHBOARD HEADER TEXT — Animated Gradient
    ═══════════════════════════════════════════════════════════════════════════ */
    .dashboard-header-text {{
        background: linear-gradient(135deg, #A78BFA 0%, #6C63FF 35%, #00D4AA 65%, #38BDF8 100%);
        background-size: 200% 200%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 2rem;
        font-weight: 800;
        margin-bottom: 2px;
        letter-spacing: -0.03em;
        animation: gradientShift 5s ease infinite;
        font-family: 'Space Grotesk', sans-serif;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       EXPANDER — Premium Accordion
    ═══════════════════════════════════════════════════════════════════════════ */
    [data-testid="stExpander"] {{
        border: 1px solid rgba(108,99,255,0.18) !important;
        border-radius: 14px !important;
        background: rgba(12,14,30,0.6) !important;
        backdrop-filter: blur(12px) !important;
        transition: border-color 0.3s ease !important;
        overflow: hidden !important;
    }}

    [data-testid="stExpander"]:hover {{
        border-color: rgba(108,99,255,0.35) !important;
    }}

    [data-testid="stExpander"] summary {{
        font-weight: 600 !important;
        color: #C4B5FD !important;
        padding: 14px 18px !important;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       PROGRESS BAR
    ═══════════════════════════════════════════════════════════════════════════ */
    .stProgress > div > div > div {{
        background: linear-gradient(90deg, var(--primary), var(--accent)) !important;
        border-radius: 10px !important;
        box-shadow: 0 0 10px var(--primary-glow) !important;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       CHECKBOX & RADIO
    ═══════════════════════════════════════════════════════════════════════════ */
    [data-testid="stCheckbox"] label {{
        color: #A0AEC0 !important;
        transition: color 0.2s ease !important;
    }}

    [data-testid="stCheckbox"]:hover label {{
        color: #C4B5FD !important;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       CAPTION TEXT
    ═══════════════════════════════════════════════════════════════════════════ */
    [data-testid="stCaptionContainer"] {{
        color: #4A5568 !important;
        font-style: italic !important;
        font-size: 0.8rem !important;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       PAGE NAVIGATION LINKS IN SIDEBAR
    ═══════════════════════════════════════════════════════════════════════════ */
    [data-testid="stSidebarNav"] a {{
        border-radius: 10px !important;
        padding: 8px 12px !important;
        transition: all 0.3s ease !important;
        color: #8892A4 !important;
        font-weight: 500 !important;
    }}

    [data-testid="stSidebarNav"] a:hover {{
        background: rgba(108,99,255,0.12) !important;
        color: #C4B5FD !important;
        transform: translateX(4px);
    }}

    [data-testid="stSidebarNav"] a[aria-current="page"] {{
        background: linear-gradient(135deg, rgba(108,99,255,0.2), rgba(0,212,170,0.1)) !important;
        color: #A78BFA !important;
        border: 1px solid rgba(108,99,255,0.25) !important;
        font-weight: 700 !important;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       FLOATING BADGE / TAG
    ═══════════════════════════════════════════════════════════════════════════ */
    .luxury-badge {{
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: linear-gradient(135deg, rgba(108,99,255,0.15), rgba(0,212,170,0.1));
        border: 1px solid rgba(108,99,255,0.3);
        border-radius: 20px;
        padding: 5px 14px;
        font-size: 0.8rem;
        font-weight: 700;
        color: #A78BFA;
        letter-spacing: 0.06em;
        animation: cardPulseGlow 3s ease-in-out infinite;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       BLOCK CONTAINER PADDING FIX
    ═══════════════════════════════════════════════════════════════════════════ */
    .main .block-container {{
        padding-top: 2rem !important;
        padding-bottom: 4rem !important;
        max-width: 1400px !important;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       SECTION DIVIDER WITH GLOW LABEL
    ═══════════════════════════════════════════════════════════════════════════ */
    .glow-divider {{
        display: flex;
        align-items: center;
        gap: 16px;
        margin: 32px 0 24px;
    }}

    .glow-divider::before, .glow-divider::after {{
        content: "";
        flex: 1;
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(108,99,255,0.4), transparent);
    }}

    .glow-divider span {{
        color: #6C63FF;
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.15em;
        white-space: nowrap;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       COLUMN STAGGER ANIMATION
    ═══════════════════════════════════════════════════════════════════════════ */
    [data-testid="column"]:nth-child(1) {{ animation: fadeUp 0.6s 0.0s both; }}
    [data-testid="column"]:nth-child(2) {{ animation: fadeUp 0.6s 0.1s both; }}
    [data-testid="column"]:nth-child(3) {{ animation: fadeUp 0.6s 0.2s both; }}
    [data-testid="column"]:nth-child(4) {{ animation: fadeUp 0.6s 0.3s both; }}
    [data-testid="column"]:nth-child(5) {{ animation: fadeUp 0.6s 0.4s both; }}

    /* ═══════════════════════════════════════════════════════════════════════════
       HERO SECTION NEON RING
    ═══════════════════════════════════════════════════════════════════════════ */
    @keyframes ringPulse {{
        0%, 100% {{ transform: scale(1);    opacity: 0.5; }}
        50%       {{ transform: scale(1.08); opacity: 0.2; }}
    }}

    .hero-ring {{
        position: absolute;
        border-radius: 50%;
        border: 1px solid rgba(108,99,255,0.3);
        animation: ringPulse 3s ease-in-out infinite;
        pointer-events: none;
    }}

    /* ═══════════════════════════════════════════════════════════════════════════
       TOOLTIP OVERRIDES
    ═══════════════════════════════════════════════════════════════════════════ */
    [data-testid="stTooltipIcon"] {{
        color: rgba(108,99,255,0.6) !important;
        transition: color 0.2s ease !important;
    }}

    [data-testid="stTooltipIcon"]:hover {{
        color: #A78BFA !important;
    }}

    </style>
    """)


def render_glass_kpi(icon: str, label: str, value: str, description: str):
    """Renders a single ultra-premium glassmorphic KPI card with animations."""
    st.html(f"""
    <div class="glass-kpi-card">
        <div class="kpi-header">
            <span class="kpi-icon-container">{icon}</span>
            <span class="kpi-title-text">{label}</span>
        </div>
        <div class="kpi-value-text">{value}</div>
        <div class="kpi-accent-bar"></div>
        <div class="kpi-desc-text">{description}</div>
    </div>
    """)


def render_luxury_header(icon: str, title: str, subtitle: str = ""):
    """Renders a premium animated page header with icon and gradient text."""
    st.html(f"""
    <div style="
        display: flex;
        align-items: center;
        gap: 20px;
        margin-bottom: 8px;
        animation: cinematicEntrance 0.7s cubic-bezier(0.23, 1, 0.32, 1) forwards;
    ">
        <div style="
            font-size: 3rem;
            filter: drop-shadow(0 0 20px rgba(108,99,255,0.6)) drop-shadow(0 0 40px rgba(0,212,170,0.3));
            animation: cardPulseGlow 3s ease-in-out infinite;
            line-height: 1;
        ">{icon}</div>
        <div>
            <h1 class="dashboard-header-text" style="margin:0; font-size:2.2rem;">{title}</h1>
            <p style="margin:4px 0 0; color:#6B7280; font-size:0.9rem; font-weight:500; letter-spacing:0.02em;">{subtitle}</p>
        </div>
    </div>
    <div style="height:1px; background:linear-gradient(90deg,transparent,rgba(108,99,255,0.5),rgba(0,212,170,0.3),transparent); margin:16px 0 28px;"></div>
    """)


def render_stat_badge(label: str, value: str, color: str = "#6C63FF"):
    """Renders a compact inline stat badge."""
    st.html(f"""
    <span class="luxury-badge" style="border-color: {color}40; color: {color};">
        {label}: <strong>{value}</strong>
    </span>
    """)
