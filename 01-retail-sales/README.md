# Retail Sales & Inventory Analytics

Sales, profit, discount and category performance for a retail business.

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
- Total sample revenue ₹78,855,059, profit ₹24,153,532 (30.6% margin).
- Top category: Electronics.
- Top region: South.
- High discounts should be checked against margin before promotions.

## Run
```bash
pip install pandas numpy matplotlib seaborn scikit-learn openpyxl
python analysis.py
```
