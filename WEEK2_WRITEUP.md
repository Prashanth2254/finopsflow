# FinOpsFlow — Week 2 Write-up
## FOCUS Normalization / Data Transformation
**Intern:** Kattekola Prashanth | Data Analytics, Batch-24, Team Group 44

### Objective
Standardize raw cloud billing data into the FOCUS (FinOps Open Cost and Usage Specification) format so costs from different providers can be compared in one common structure.

### What I did
1. Mapped raw fields to FOCUS columns: BillingPeriodStart, ChargePeriodStart, ServiceName, ServiceCategory, RegionName, ResourceType, SubAccountName (team), UsageQuantity, PricingUnit, ListUnitPrice, BilledCost, EffectiveCost, BillingCurrency.
2. Calculated EffectiveCost with a sample 10% committed-use discount and derived Savings (BilledCost − EffectiveCost).
3. Loaded the normalized data into SQLite and ran cost queries by service and region.

### Key findings
- Standardizing fields makes multi-cloud cost comparison possible in a single table.
- EffectiveCost vs BilledCost clearly shows discount impact and savings per service.
- Region-wise view helps identify where spend is concentrated.

### Tools used
Python, Pandas, SQLite, SQL.

### Next steps
Connect GitHub, maintain daily commits, and prepare for the mid review with Week 1 + Week 2 write-ups.
