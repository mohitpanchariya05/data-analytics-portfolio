# Loan Default Risk Analysis

Credit risk EDA + logistic regression baseline.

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
- Sample default rate 23.3%.
- Logistic regression AUC 0.797, accuracy 0.787 (baseline, sample data).
- Lower credit score and higher loan-to-income indicate higher risk.

## Run
```bash
pip install pandas numpy matplotlib seaborn scikit-learn openpyxl
python analysis.py
```
