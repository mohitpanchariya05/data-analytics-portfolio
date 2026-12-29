# Power BI model - Superstore Sales Analysis

Import `data.csv` via Power Query, set correct types, create a Date table if date column exists, relate fact to dimensions.

## DAX measures
```dax
Total Sales = SUM(superstore[sales])
Total Profit = SUM(superstore[profit])
Profit Ratio = DIVIDE([Total Profit],[Total Sales])
```

## Report pages
1. Executive KPIs (cards + slicers)
2. Trend (line/column)
3. Breakdown (bar/matrix) with drill-through
Row-Level Security: create role filtered by region/category as applicable.
