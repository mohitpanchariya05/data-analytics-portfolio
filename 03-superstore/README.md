# Superstore Sales Analysis

Segment, region, category and discount-profit analysis (classic superstore-style sample).

> **Data:** SAMPLE synthetic data generated for portfolio demonstration. Not real company/customer data.

## Tools
Excel dashboard, SQL, Python (pandas/NumPy/Matplotlib/Seaborn/scikit-learn), Power BI-ready model + DAX, statistics.

## Files
- `data.csv` sample dataset
- `queries.sql` SQL analysis (joins/CTE/window functions where relevant)
- `analysis.py` + `notebook.ipynb` Python EDA
- `dashboard.xlsx` Excel dashboard + data
- `powerbi_dax.md` Power BI model & DAX measures
- `chart.png` key visual

## Key insights
- Sample sales ₹9,784,884, profit ₹894,313.
- Best segment by sales: Corporate.
- Deep discounts erode profit - cap discount by category.

## Run
```bash
pip install pandas numpy matplotlib seaborn scikit-learn openpyxl
python analysis.py
```
