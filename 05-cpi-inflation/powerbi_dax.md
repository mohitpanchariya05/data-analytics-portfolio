# Power BI model - CPI & Inflation Analysis

Import `data.csv` via Power Query, set correct types, create a Date table if date column exists, relate fact to dimensions.

## DAX measures
```dax
Avg CPI = AVERAGE(cpi[cpi_index])
CPI YoY % = DIVIDE([Avg CPI]-CALCULATE([Avg CPI],DATEADD(Calendar[Date],-12,MONTH)),CALCULATE([Avg CPI],DATEADD(Calendar[Date],-12,MONTH)))
```

## Report pages
1. Executive KPIs (cards + slicers)
2. Trend (line/column)
3. Breakdown (bar/matrix) with drill-through
Row-Level Security: create role filtered by region/category as applicable.
