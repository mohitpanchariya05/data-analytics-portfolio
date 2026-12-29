# Power BI model - Digital Payments (UPI-style) Analysis

Import `data.csv` via Power Query, set correct types, create a Date table if date column exists, relate fact to dimensions.

## DAX measures
```dax
Total Transactions = SUM(payments[transactions])
Total Value Cr = SUM(payments[value_crore])
Avg Success Rate = AVERAGE(payments[success_rate])
```

## Report pages
1. Executive KPIs (cards + slicers)
2. Trend (line/column)
3. Breakdown (bar/matrix) with drill-through
Row-Level Security: create role filtered by region/category as applicable.
