# Power BI model - Retail Sales & Inventory Analytics

Import `data.csv` via Power Query, set correct types, create a Date table if date column exists, relate fact to dimensions.

## DAX measures
```dax
Total Revenue = SUM(retail[revenue])
Total Profit = SUM(retail[profit])
Profit Margin % = DIVIDE([Total Profit],[Total Revenue])
Avg Order Value = DIVIDE([Total Revenue],COUNTROWS(retail))
```

## Report pages
1. Executive KPIs (cards + slicers)
2. Trend (line/column)
3. Breakdown (bar/matrix) with drill-through
Row-Level Security: create role filtered by region/category as applicable.
