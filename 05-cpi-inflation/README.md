# CPI & Inflation Analysis

Consumer price index trends by category (sample index data).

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
- Food and fuel typically drive headline inflation volatility.
- Use YoY change, not index level, to communicate inflation.
- Category weights matter for household impact.

## Run
```bash
pip install pandas numpy matplotlib seaborn scikit-learn openpyxl
python analysis.py
```
