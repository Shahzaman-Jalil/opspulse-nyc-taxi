# 🚖 OpsPulse — NYC Taxi ETL Pipeline
![Python](https://img.shields.io/badge/Python-3.13-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue)
![Pandas](https://img.shields.io/badge/Pandas-2.3-green)
![pytest](https://img.shields.io/badge/pytest-passing-brightgreen)

## 📓 Main Notebook
[▶ View NYC Taxi ETL Pipeline](nyc_taxi.ipynb)

---

## 📌 Project Overview
An end-to-end ETL pipeline built on the **NYC Yellow Taxi Trip Dataset (January 2024)** containing **2.8 million rows** of real-world trip data.

This project demonstrates core Data Engineering concepts including data ingestion, transformation, loading into a relational database, SQL analytics, and automated data quality testing.

---

## 🏗️ Architecture — Medallion Pattern
```
Raw Parquet File
      ↓
🥉 Bronze Layer  →  Raw data preserved as-is (CSV)
      ↓
🥈 Silver Layer  →  Cleaned & transformed data loaded into PostgreSQL
      ↓
📊 Analytics     →  SQL queries + CSV exports
```

---

## ⚙️ Tech Stack
| Tool | Purpose |
|------|---------|
| Python 3.13 | Core programming language |
| Pandas | Data transformation |
| PostgreSQL 16 | Relational database |
| SQLAlchemy | Python-PostgreSQL connection |
| pytest | Data quality testing |
| Jupyter Notebook | Development environment |
| Git & GitHub | Version control |

---

## 🔄 ETL Process

### 1. Extract
- Source: NYC TLC Trip Record Data — January 2024
- Format: Parquet file
- Size: 2,964,624 rows

### 2. Transform (Silver Layer)
- Handled missing values in `passenger_count`, `RatecodeID`, `store_and_fwd_flag`, `congestion_surcharge`, `Airport_fee`
- Removed invalid records where `fare_amount <= 0` or `trip_distance <= 0`
- Final clean rows: **2,869,714**

### 3. Load
- Loaded silver data into PostgreSQL using SQLAlchemy
- Table: `nyc_taxi_silver`

---

## 📊 SQL Analytics Queries
10 analytics queries written covering:
- Aggregations — `COUNT`, `AVG`, `SUM`, `GROUP BY`
- Window Functions — `RANK`, `ROW_NUMBER`, `LAG`, `NTILE`
- CTEs — Common Table Expressions
- CASE statements — Trip categorization
- NULL handling
- HAVING clause

---

## ✅ Data Quality Tests (pytest)
```python
test_no_negative_fare      ✅ PASSED
test_no_negative_distance  ✅ PASSED  
test_row_count             ✅ PASSED
```

---

## 📁 Project Structure
```
opspulse-nyc-taxi/
│
├── nyc_taxi.ipynb          # Main ETL pipeline notebook
├── test_nyc_taxi.py        # Data quality tests
├── payment_analysis.csv    # Payment type analysis
├── trip_category_analysis.csv  # Trip category breakdown
├── fare_rank.csv           # Fare ranking by payment type
├── revenue_analysis.csv    # Revenue analysis
├── high_value_trips.csv    # High value trip filter
├── lag_analysis.csv        # LAG window function output
├── ntile_analysis.csv      # NTILE quartile analysis
├── null_analysis.csv       # NULL handling results
├── having_analysis.csv     # HAVING clause results
└── .gitignore
```

---

## 🚀 How to Run
```bash
# 1. Clone the repo
git clone https://github.com/Shahzaman-Jalil/opspulse-nyc-taxi.git

# 2. Install dependencies
pip install pandas sqlalchemy psycopg2 pytest jupyter

# 3. Download NYC Taxi dataset
# https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page
# Download: yellow_tripdata_2024-01.parquet

# 4. Run the notebook
jupyter notebook nyc_taxi.ipynb

# 5. Run tests
pytest test_nyc_taxi.py -v
```

---

## 📈 Key Insights
| Payment Type | Total Trips | Avg Fare |
|---|---|---|
| Credit Card (1) | 2,298,390 | $18.38 |
| Cash (2) | 422,753 | $18.62 |
| No Charge (3) | 10,563 | $17.18 |
| Dispute (4) | 22,759 | $19.77 |

---

## 👤 Author
**Muhammad Shahzaman Jalil**  
Aspiring Data Engineer  
[GitHub](https://github.com/Shahzaman-Jalil)
