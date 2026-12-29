# Power BI model - Loan Default Risk Analysis

Import `data.csv` via Power Query, set correct types, create a Date table if date column exists, relate fact to dimensions.

## DAX measures
```dax
Default Rate = DIVIDE(SUM(loans[defaulted]),COUNTROWS(loans))
Avg Credit Score = AVERAGE(loans[credit_score])
Total Loan Amount = SUM(loans[loan_amount])
```

## Report pages
1. Executive KPIs (cards + slicers)
2. Trend (line/column)
3. Breakdown (bar/matrix) with drill-through
Row-Level Security: create role filtered by region/category as applicable.
