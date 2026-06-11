# ✈️ Airline Revenue Analytics Platform

A comprehensive business intelligence platform for airline revenue managers, data analysts, and C-suite executives. Ingest raw flight/booking data, run SQL-powered analytics, and explore everything through an interactive Streamlit dashboard.

---

## 🏗️ Architecture

```
DATA SOURCES (CSV)
    ↓
ETL PIPELINE (Python + Pandas)
  └── Ingest → Transform → Aggregate
    ↓
DATABASE LAYER (SQLite)
  └── flights · bookings · routes · passengers · revenue_summary
    ↓
ANALYTICS ENGINE (Python + SQL)
  └── Revenue KPIs · Load Factor · Route Profitability · Forecasting
    ↓
FRONTEND (Streamlit + Plotly)
  └── 6 Interactive Pages + PDF/CSV Export
```

---

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. One-command launch
```bash
python run.py
```

This will:
1. Generate 2 years of synthetic airline data (~50k bookings)
2. Run the full ETL pipeline
3. Launch the Streamlit dashboard at http://localhost:8501

---

## 📁 Project Structure

```
airline_revenue_analytics/
├── data/
│   ├── raw/                    # Raw CSVs (auto-generated)
│   ├── processed/              # Enriched outputs from ETL
│   └── sample/
│       └── generate_sample_data.py
├── database/
│   ├── schema.sql              # All CREATE TABLE statements
│   ├── db_connect.py           # SQLite connector
│   └── airline_revenue.db      # SQLite DB (auto-created)
├── etl/
│   ├── ingest.py               # Load, validate, deduplicate CSVs
│   ├── transform.py            # KPI feature engineering
│   ├── aggregate.py            # Pre-aggregate to revenue_summary
│   └── pipeline.py             # Master ETL runner
├── analytics/
│   ├── revenue_metrics.py      # RPK, Yield, PRASK
│   ├── load_factor.py          # Occupancy analytics
│   ├── route_profitability.py  # Cost vs revenue per route
│   ├── forecasting.py          # SARIMA + Holt-Winters
│   └── sql_queries.py          # Reusable SQL library
├── dashboard/
│   ├── app.py                  # Main Streamlit entry point
│   ├── pages/
│   │   ├── 1_Overview.py       # KPI summary
│   │   ├── 2_Revenue.py        # Revenue deep-dive
│   │   ├── 3_Routes.py         # Route profitability
│   │   ├── 4_Load_Factor.py    # Occupancy analytics
│   │   ├── 5_Forecasting.py    # Demand & revenue forecast
│   │   └── 6_Data_Explorer.py  # Live SQL query interface
│   └── components/
│       ├── charts.py           # Plotly chart builders
│       ├── filters.py          # Sidebar filter widgets
│       └── kpi_cards.py        # Metric card layout
├── reports/
│   └── export.py               # PDF/CSV export generator
├── powerbi/
│   └── README.md               # Power BI connection guide + DAX measures
├── config.py                   # Settings, paths, constants
├── requirements.txt
├── run.py                      # One-command launcher
└── README.md
```

---

## 📊 Dashboard Pages

| Page | Features |
|------|----------|
| 📊 **Overview** | 9 KPI cards, revenue trend, class donut, top-10 routes, recent bookings table |
| 💰 **Revenue** | Monthly trend, YoY comparison, airline/class breakdown, booking window scatter |
| 🗺️ **Routes** | Profit ranking waterfall, bubble chart, top/bottom margins, OLS trendline |
| 💺 **Load Factor** | Route×month heatmap, 4 gauge charts, peak vs off-peak, class utilisation |
| 🔮 **Forecasting** | SARIMA/Holt-Winters, adjustable horizon, CI bands, seasonal decomposition |
| 🔍 **Data Explorer** | Live SQL editor, schema browser, 6 quick queries, CSV/Excel export, auto-chart |

---

## 📈 Analytics Features

### Revenue KPIs
- **RPK** — Revenue Passenger Kilometres
- **ASK** — Available Seat Kilometres
- **Yield** — Revenue per RPK (USD/km)
- **PRASK** — Passenger Revenue per ASK
- **Load Factor** — Seat occupancy rate

### Forecasting
- **SARIMA(1,1,1)(1,1,1,12)** — Seasonal ARIMA for 24+ months of data
- **Holt-Winters** — Exponential smoothing fallback for shorter series
- **Seasonal Decomposition** — Trend + Seasonal + Residual breakdown
- 80% **confidence intervals** on all forecasts

---

## 🗄️ Database Schema

| Table | Description |
|-------|-------------|
| `routes` | 30 origin-destination pairs with distance and cost |
| `flights` | ~7,000 flights with airline, date, seats, status |
| `passengers` | 5,000 passengers with FFP tier |
| `bookings` | ~50,000 bookings with class, fare, booking date |
| `revenue_summary` | Pre-aggregated KPIs by route/airline/month/class |

---

## ⚙️ Running Individual Steps

```bash
# Generate synthetic data only
python data/sample/generate_sample_data.py

# Run ETL only (data must exist)
python -m etl.pipeline

# Launch dashboard only (DB must be populated)
streamlit run dashboard/app.py
```

---

## 📤 Export

- **CSV**: Available on every page via download button
- **PDF**: Use `reports/export.py` programmatically
- **Power BI**: See `powerbi/README.md` for ODBC connection and DAX measures

---

## 📦 Dependencies

| Package | Use |
|---------|-----|
| streamlit | Dashboard framework |
| plotly | Interactive charts |
| pandas / numpy | Data manipulation |
| statsmodels | SARIMA, Holt-Winters, decomposition |
| scikit-learn | OLS trendline |
| faker | Synthetic data generation |
| fpdf2 | PDF export |
| openpyxl | Excel export |

---

*Built for airline revenue intelligence — from raw CSVs to boardroom-ready insights.*
