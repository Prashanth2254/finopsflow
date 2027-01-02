"""FinOpsFlow data quality checks for the FOCUS billing file.

Run: python data_quality_check.py focus_billing.csv
Checks missing values, negative costs, EffectiveCost above BilledCost,
duplicate rows, and unparseable charge dates. Prints a short summary.
"""
import csv
import sys
from collections import Counter
from datetime import date

path = sys.argv[1] if len(sys.argv) > 1 else "focus_billing.csv"
with open(path, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

missing = sum(1 for r in rows for v in r.values() if v is None or str(v).strip() == "")
negative = sum(1 for r in rows if float(r["BilledCost"]) < 0 or float(r["EffectiveCost"]) < 0)
over = sum(1 for r in rows if float(r["EffectiveCost"]) > float(r["BilledCost"]) + 0.01)
dupes = sum(c - 1 for c in Counter(tuple(r.values()) for r in rows).values() if c > 1)
bad_dates = 0
for r in rows:
    try:
        date.fromisoformat(r["ChargePeriodStart"])
    except (ValueError, KeyError):
        bad_dates += 1

billed = sum(float(r["BilledCost"]) for r in rows)
effective = sum(float(r["EffectiveCost"]) for r in rows)
print(f"Rows checked: {len(rows)}")
print(f"Missing values: {missing}")
print(f"Negative costs: {negative}")
print(f"EffectiveCost > BilledCost: {over}")
print(f"Duplicate rows: {dupes}")
print(f"Bad charge dates: {bad_dates}")
print(f"Total BilledCost: {billed:,.2f} USD")
print(f"Total EffectiveCost: {effective:,.2f} USD")
print(f"Total savings: {billed - effective:,.2f} USD")
print("Result:", "PASS - data is clean" if not (missing or negative or over or dupes or bad_dates) else "CHECK - issues found above")
