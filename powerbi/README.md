# Power BI Integration Guide

## Connecting Power BI to the Airline Revenue Analytics Database

### 1. Data Source Connection

The platform uses **SQLite** as its default database:

```
File path: database/airline_revenue.db
```

**Steps to connect:**
1. Open Power BI Desktop
2. `Get Data` → `More...` → search **ODBC**
3. Install the SQLite ODBC driver: https://www.ch-werner.de/sqliteodbc/
4. Configure DSN pointing to `airline_revenue.db`
5. Import tables: `flights`, `bookings`, `routes`, `passengers`, `revenue_summary`

---

### 2. Recommended Data Model

```
flights ──── bookings ──── passengers
   │
routes ──── revenue_summary
```

Set relationships:
- `bookings[flight_id]` → `flights[flight_id]` (Many-to-One)
- `flights[route_id]`   → `routes[route_id]`   (Many-to-One)
- `bookings[passenger_id]` → `passengers[passenger_id]` (Many-to-One)
- `revenue_summary[route_id]` → `routes[route_id]` (Many-to-One)

---

### 3. Key DAX Measures

Copy these into Power BI's DAX formula bar:

#### Revenue KPIs
```dax
Total Revenue = SUM(revenue_summary[total_revenue])

Avg Load Factor = AVERAGE(revenue_summary[load_factor])

Load Factor % = FORMAT([Avg Load Factor], "0.0%")

Total RPK = SUM(revenue_summary[rpk])

Total ASK = SUM(revenue_summary[ask])

Avg Yield = DIVIDE([Total Revenue], [Total RPK], 0)

PRASK = DIVIDE([Total Revenue], [Total ASK], 0)

Overall Avg Fare = AVERAGE(revenue_summary[avg_fare])
```

#### Bookings
```dax
Total Bookings = SUM(revenue_summary[total_bookings])

Bookings YoY % =
VAR CurrentYear = CALCULATE([Total Bookings], YEAR(revenue_summary[year_month]) = YEAR(TODAY()))
VAR PriorYear   = CALCULATE([Total Bookings], YEAR(revenue_summary[year_month]) = YEAR(TODAY()) - 1)
RETURN DIVIDE(CurrentYear - PriorYear, PriorYear, 0)
```

#### Route Profitability
```dax
Estimated Cost =
SUMX(
    revenue_summary,
    RELATED(routes[base_cost_usd]) * 0.092
)

Estimated Profit = [Total Revenue] - [Estimated Cost]

Profit Margin % = DIVIDE([Estimated Profit], [Total Revenue], 0)
```

---

### 4. Recommended Visuals

| Visual | Fields |
|--------|--------|
| KPI Card | Total Revenue, Avg Load Factor, PRASK |
| Line Chart | year_month (X) → revenue (Y), drillthrough by airline |
| Stacked Bar | airline (axis) → revenue (value) by booking_class |
| Matrix | routes (rows) × months (cols) → avg load_factor |
| Scatter | distance_km (X) × revenue (Y), size = bookings |
| Map | origin/destination airport codes (requires geocoding table) |
| Gauge | Avg Load Factor vs 80% target |

---

### 5. Refresh Schedule

- Use Power BI's **Scheduled Refresh** after running `python run.py` to re-ingest data
- For live data, publish to Power BI Service and configure a **Gateway** pointing to the SQLite file

---

### 6. Export to CSV for Power BI (Alternative)

Instead of ODBC, export the pre-aggregated table:

```bash
python -c "
from database.db_connect import execute_query
df = execute_query('SELECT * FROM revenue_summary')
df.to_csv('powerbi/revenue_summary_export.csv', index=False)
print('Exported', len(df), 'rows')
"
```

Then in Power BI: `Get Data` → `Text/CSV` → select `revenue_summary_export.csv`
