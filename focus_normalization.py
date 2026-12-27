"""FinOpsFlow Week 2: FOCUS Normalization / Data Transformation
Transforms raw billing data into FOCUS-style standard columns:
BillingPeriodStart, ServiceName, RegionName, ResourceType,
BilledCost, EffectiveCost, UsageQuantity, PricingUnit.
"""
import sqlite3
import pandas as pd

df = pd.read_csv("raw_billing.csv", parse_dates=["billing_date"])
print(f"Raw rows: {len(df)}")

focus = pd.DataFrame({
    "BillingPeriodStart": df["billing_date"].dt.to_period("M").dt.start_time.dt.date,
    "ChargePeriodStart": df["billing_date"].dt.date,
    "ServiceName": df["service"],
    "ServiceCategory": "Cloud",
    "RegionName": df["region"],
    "ResourceType": df["service"] + " Instance",
    "SubAccountName": df["team"],
    "UsageQuantity": df["usage_quantity"],
    "PricingUnit": "Units",
    "ListUnitPrice": df["unit_rate"],
    "BilledCost": df["cost"],
    # EffectiveCost applies a sample 10% committed-use discount
    "EffectiveCost": (df["cost"] * 0.90).round(2),
    "BillingCurrency": "USD",
})
focus["Savings"] = (focus["BilledCost"] - focus["EffectiveCost"]).round(2)
focus.to_csv("focus_billing.csv", index=False)
print(f"FOCUS rows: {len(focus)}")

con = sqlite3.connect("finops_focus.db")
focus.to_sql("focus_billing", con, if_exists="replace", index=False)
print("\nBilled vs Effective cost by service:")
print(pd.read_sql("""
SELECT ServiceName, ROUND(SUM(BilledCost),2) billed,
       ROUND(SUM(EffectiveCost),2) effective,
       ROUND(SUM(Savings),2) savings
FROM focus_billing GROUP BY ServiceName ORDER BY billed DESC""", con).to_string(index=False))
print("\nCost by region:")
print(pd.read_sql("""
SELECT RegionName, ROUND(SUM(EffectiveCost),2) effective_cost
FROM focus_billing GROUP BY RegionName ORDER BY effective_cost DESC""", con).to_string(index=False))
con.close()
print("\nDone. Files: focus_billing.csv, finops_focus.db")
