"""FinOpsFlow Week 1: Billing Ingestion / OLAP Setup
Generates sample cloud billing data, ingests it, cleans it,
and loads it into a SQLite star-schema (OLAP) database.
"""
import random, sqlite3
from datetime import date, timedelta
import pandas as pd

random.seed(42)
services = ["Compute", "Storage", "Database", "Network", "AI/ML"]
regions = ["ap-south-1", "us-east-1", "eu-west-1"]
teams = ["Engineering", "Data", "Product", "Marketing"]
start = date(2026, 12, 1)

rows = []
for i in range(500):
    d = start + timedelta(days=random.randint(0, 27))
    usage = round(random.uniform(1, 500), 2)
    rate = round(random.uniform(0.02, 2.5), 4)
    rows.append({
        "billing_date": d.isoformat(),
        "service": random.choice(services),
        "region": random.choice(regions),
        "team": random.choice(teams),
        "usage_quantity": usage,
        "unit_rate": rate,
        "cost": round(usage * rate, 2),
    })

df = pd.DataFrame(rows)
df.to_csv("raw_billing.csv", index=False)
print(f"Ingested {len(df)} raw billing rows")

# Cleaning: types, nulls, duplicates, negative costs
df["billing_date"] = pd.to_datetime(df["billing_date"])
df = df.dropna().drop_duplicates()
df = df[df["cost"] >= 0]
print(f"Clean rows: {len(df)}")

# OLAP star schema in SQLite
con = sqlite3.connect("finops_olap.db")
cur = con.cursor()
cur.executescript("""
DROP TABLE IF EXISTS fact_billing;
DROP TABLE IF EXISTS dim_date;
DROP TABLE IF EXISTS dim_service;
CREATE TABLE dim_date (date_key TEXT PRIMARY KEY, day INT, month INT, year INT);
CREATE TABLE dim_service (service_key TEXT PRIMARY KEY, category TEXT);
CREATE TABLE fact_billing (
  billing_date TEXT, service TEXT, region TEXT, team TEXT,
  usage_quantity REAL, unit_rate REAL, cost REAL
);
""")
for d in sorted(df["billing_date"].dt.date.unique()):
    cur.execute("INSERT INTO dim_date VALUES (?,?,?,?)", (str(d), d.day, d.month, d.year))
for s in services:
    cur.execute("INSERT INTO dim_service VALUES (?,?)", (s, "Cloud"))
df.assign(billing_date=df["billing_date"].dt.date.astype(str)).to_sql(
    "fact_billing", con, if_exists="append", index=False)
con.commit()

print("\nCost by service:")
print(pd.read_sql("SELECT service, ROUND(SUM(cost),2) total_cost FROM fact_billing GROUP BY service ORDER BY total_cost DESC", con).to_string(index=False))
print("\nCost by team:")
print(pd.read_sql("SELECT team, ROUND(SUM(cost),2) total_cost FROM fact_billing GROUP BY team ORDER BY total_cost DESC", con).to_string(index=False))
print("\nDaily cost trend (first 7 days):")
print(pd.read_sql("SELECT billing_date, ROUND(SUM(cost),2) daily_cost FROM fact_billing GROUP BY billing_date ORDER BY billing_date LIMIT 7", con).to_string(index=False))
con.close()
print("\nDone. Files: raw_billing.csv, finops_olap.db")
