# Digital Payments (UPI-style) Analysis

Monthly transaction volume, value, success rate and growth - PhonePe-style case study on sample data.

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
- Sample total transactions 16,203,059.
- Leading app by volume: Wallet C.
- Track success rate alongside volume; growth with falling success hurts trust.

## Run
```bash
pip install pandas numpy matplotlib seaborn scikit-learn openpyxl
python analysis.py
```
