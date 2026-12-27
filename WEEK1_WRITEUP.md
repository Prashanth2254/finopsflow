# FinOpsFlow — Week 1 Write-up
## Billing Ingestion / OLAP Setup
**Intern:** Kattekola Prashanth | Data Analytics, Batch-24, Team Group 44

### Objective
Build the foundation of FinOpsFlow by ingesting cloud billing data, cleaning it, and loading it into an OLAP-style star schema so cost analysis queries run fast and consistently.

### What I did
1. **Ingestion:** Generated/loaded 500 cloud billing records with date, service (Compute, Storage, Database, Network, AI/ML), region, team, usage quantity, unit rate, and cost into a raw CSV layer.
2. **Cleaning:** Converted date types, removed nulls and duplicates, and filtered invalid negative costs using Python (Pandas).
3. **OLAP setup:** Created a SQLite star schema with a fact table (`fact_billing`) and dimension tables (`dim_date`, `dim_service`).
4. **Analysis queries:** Ran aggregation queries for cost by service, cost by team, and daily cost trend.

### Key findings
- Compute is the highest-cost service, followed by Database and AI/ML.
- Marketing team has the highest spend among teams, so cost allocation/tagging review is needed.
- Daily cost varies significantly, showing the need for anomaly alerts in later weeks.

### Tools used
Python, Pandas, SQLite, SQL.

### Next week
Week 2: FOCUS normalization and data transformation — standardizing billing fields into a common format across cloud providers.
