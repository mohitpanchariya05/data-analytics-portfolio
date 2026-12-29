import os, json, numpy as np, pandas as pd
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, seaborn as sns
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
rng=np.random.default_rng(42); ROOT=os.path.dirname(os.path.abspath(__file__))
sns.set_theme(style='whitegrid')
def save(df,proj,name='data.csv'):
    d=os.path.join(ROOT,proj); os.makedirs(d,exist_ok=True); df.to_csv(os.path.join(d,name),index=False); return d
def excel(df,proj,title,kpis,group_col,val_col):
    d=os.path.join(ROOT,proj); wb=Workbook(); ws=wb.active; ws.title='Dashboard'
    ws['A1']=title; ws['A1'].font=Font(size=16,bold=True,color='FFFFFF'); ws['A1'].fill=PatternFill('solid',fgColor='1E5945'); ws.merge_cells('A1:F1')
    ws['A2']='SAMPLE DATA - synthetic, for portfolio demonstration'; ws['A2'].font=Font(italic=True)
    r=4
    for k,v in kpis.items(): ws.cell(r,1,k).font=Font(bold=True); ws.cell(r,2,v); r+=1
    r+=1; ws.cell(r,1,group_col).font=Font(bold=True); ws.cell(r,2,val_col).font=Font(bold=True); r+=1
    g=df.groupby(group_col)[val_col].sum().sort_values(ascending=False)
    for k,v in g.items(): ws.cell(r,1,str(k)); ws.cell(r,2,round(float(v),2)); r+=1
    for c in range(1,7): ws.column_dimensions[get_column_letter(c)].width=22
    ws2=wb.create_sheet('Data')
    for j,c in enumerate(df.columns,1): ws2.cell(1,j,c).font=Font(bold=True)
    for i,row in enumerate(df.head(500).itertuples(index=False),2):
        for j,v in enumerate(row,1): ws2.cell(i,j,v)
    ws2.freeze_panes='A2'; ws2.auto_filter.ref=ws2.dimensions
    wb.save(os.path.join(d,'dashboard.xlsx'))
def chart(df,proj,x,y,kind='bar'):
    d=os.path.join(ROOT,proj); plt.figure(figsize=(8,4.5))
    if kind=='bar': sns.barplot(data=df,x=x,y=y,estimator=sum,errorbar=None)
    elif kind=='line': sns.lineplot(data=df,x=x,y=y,estimator='mean',errorbar=None,marker='o')
    else: sns.histplot(data=df,x=x,kde=True)
    plt.xticks(rotation=30,ha='right'); plt.tight_layout(); plt.savefig(os.path.join(d,'chart.png'),dpi=150); plt.close()
def docs(proj,title,desc,sql,insights,dax):
    d=os.path.join(ROOT,proj)
    open(os.path.join(d,'README.md'),'w').write(f"# {title}\n\n{desc}\n\n> **Data:** SAMPLE synthetic data generated for portfolio demonstration. Not real company/customer data.\n\n## Tools\nExcel dashboard, SQL, Python (pandas/NumPy/Matplotlib/Seaborn/scikit-learn), Power BI-ready model + DAX, statistics.\n\n## Files\n- `data.csv` sample dataset\n- `queries.sql` SQL analysis (joins/CTE/window functions where relevant)\n- `analysis.py` + `notebook.ipynb` Python EDA\n- `dashboard.xlsx` Excel dashboard + data\n- `powerbi_dax.md` Power BI model & DAX measures\n- `chart.png` key visual\n\n## Key insights\n"+"\n".join(f"- {i}" for i in insights)+"\n\n## Run\n```bash\npip install pandas numpy matplotlib seaborn scikit-learn openpyxl\npython analysis.py\n```\n")
    open(os.path.join(d,'queries.sql'),'w').write(sql)
    open(os.path.join(d,'powerbi_dax.md'),'w').write(f"# Power BI model - {title}\n\nImport `data.csv` via Power Query, set correct types, create a Date table if date column exists, relate fact to dimensions.\n\n## DAX measures\n```dax\n"+dax+"\n```\n\n## Report pages\n1. Executive KPIs (cards + slicers)\n2. Trend (line/column)\n3. Breakdown (bar/matrix) with drill-through\nRow-Level Security: create role filtered by region/category as applicable.\n")
    code=f"import pandas as pd, numpy as np\nimport matplotlib; matplotlib.use('Agg')\nimport matplotlib.pyplot as plt, seaborn as sns\ndf=pd.read_csv('data.csv')\nprint(df.shape); print(df.info()); print(df.describe(include='all').T)\nprint('Missing:\\n',df.isna().sum())\nprint(df.head())\n"
    open(os.path.join(d,'analysis.py'),'w').write(code)
    nb={"cells":[{"cell_type":"markdown","metadata":{},"source":[f"# {title} - EDA\nSample synthetic data."]},{"cell_type":"code","execution_count":None,"metadata":{},"outputs":[],"source":code.splitlines(True)}],"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}},"nbformat":4,"nbformat_minor":5}
    json.dump(nb,open(os.path.join(d,'notebook.ipynb'),'w'),indent=1)

#1 retail
n=1200; dates=pd.date_range('2025-01-01',periods=365)
df=pd.DataFrame({'order_id':range(1,n+1),'date':rng.choice(dates,n),'region':rng.choice(['North','South','East','West'],n),'category':rng.choice(['Electronics','Fashion','Grocery','Home'],n),'product':rng.choice(['Phone','Shirt','Rice','Lamp','Laptop','Shoes'],n),'quantity':rng.integers(1,6,n),'unit_price':rng.integers(199,50000,n),'discount_pct':rng.choice([0,5,10,15,20],n)})
df['revenue']=df.quantity*df.unit_price*(1-df.discount_pct/100); df['cost']=df.revenue*rng.uniform(.55,.85,n); df['profit']=df.revenue-df.cost
save(df,'01-retail-sales'); chart(df,'01-retail-sales','category','revenue')
excel(df,'01-retail-sales','Retail Sales Dashboard',{'Total Revenue':round(df.revenue.sum()),'Total Profit':round(df.profit.sum()),'Orders':n,'Avg Order Value':round(df.revenue.mean())},'category','revenue')
docs('01-retail-sales','Retail Sales & Inventory Analytics','Sales, profit, discount and category performance for a retail business.',
"-- Revenue by category\nSELECT category, SUM(revenue) revenue, SUM(profit) profit FROM retail GROUP BY category ORDER BY revenue DESC;\n-- Monthly trend with window\nWITH m AS (SELECT DATE_TRUNC('month',date) month, SUM(revenue) revenue FROM retail GROUP BY 1) SELECT *, LAG(revenue) OVER(ORDER BY month) prev_month FROM m;\n-- Top products rank\nSELECT product, SUM(revenue) revenue, RANK() OVER(ORDER BY SUM(revenue) DESC) rnk FROM retail GROUP BY product;\n",
[f"Total sample revenue ₹{df.revenue.sum():,.0f}, profit ₹{df.profit.sum():,.0f} ({df.profit.sum()/df.revenue.sum()*100:.1f}% margin).",f"Top category: {df.groupby('category').revenue.sum().idxmax()}.",f"Top region: {df.groupby('region').revenue.sum().idxmax()}.",'High discounts should be checked against margin before promotions.'],
"Total Revenue = SUM(retail[revenue])\nTotal Profit = SUM(retail[profit])\nProfit Margin % = DIVIDE([Total Profit],[Total Revenue])\nAvg Order Value = DIVIDE([Total Revenue],COUNTROWS(retail))")

#2 loan
n=1500; income=rng.integers(15000,200000,n); loan=rng.integers(50000,2000000,n); credit=rng.integers(300,900,n)
prob=1/(1+np.exp(-(-2+(loan/income/12)*.4-(credit-600)/150)))
df=pd.DataFrame({'customer_id':range(1,n+1),'age':rng.integers(21,65,n),'monthly_income':income,'loan_amount':loan,'credit_score':credit,'employment':rng.choice(['Salaried','Self-employed','Business'],n),'city':rng.choice(['Delhi','Mumbai','Jaipur','Pune','Lucknow'],n)})
df['defaulted']=(rng.random(n)<prob).astype(int)
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, accuracy_score
X=df[['age','monthly_income','loan_amount','credit_score']]; y=df.defaulted
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42)
m=LogisticRegression(max_iter=1000).fit(Xtr,ytr); auc=roc_auc_score(yte,m.predict_proba(Xte)[:,1]); acc=accuracy_score(yte,m.predict(Xte))
save(df,'02-loan-default'); chart(df,'02-loan-default','credit_score','defaulted','hist')
excel(df,'02-loan-default','Loan Default Dashboard',{'Customers':n,'Default Rate %':round(df.defaulted.mean()*100,2),'Avg Credit Score':round(df.credit_score.mean()),'Model AUC':round(auc,3)},'employment','defaulted')
docs('02-loan-default','Loan Default Risk Analysis','Credit risk EDA + logistic regression baseline.',
"SELECT employment, COUNT(*) customers, AVG(defaulted)*100 default_rate FROM loans GROUP BY employment;\nSELECT CASE WHEN credit_score<550 THEN 'Poor' WHEN credit_score<700 THEN 'Fair' ELSE 'Good' END band, AVG(defaulted)*100 default_rate FROM loans GROUP BY band;\n",
[f"Sample default rate {df.defaulted.mean()*100:.1f}%.",f"Logistic regression AUC {auc:.3f}, accuracy {acc:.3f} (baseline, sample data).",'Lower credit score and higher loan-to-income indicate higher risk.'],
"Default Rate = DIVIDE(SUM(loans[defaulted]),COUNTROWS(loans))\nAvg Credit Score = AVERAGE(loans[credit_score])\nTotal Loan Amount = SUM(loans[loan_amount])")
open(os.path.join(ROOT,'02-loan-default','analysis.py'),'a').write("\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.metrics import roc_auc_score\nX=df[['age','monthly_income','loan_amount','credit_score']]; y=df['defaulted']\nXtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42)\nmodel=LogisticRegression(max_iter=1000).fit(Xtr,ytr)\nprint('AUC',roc_auc_score(yte,model.predict_proba(Xte)[:,1]))\n")

#3 superstore
n=1000; df=pd.DataFrame({'order_id':range(1,n+1),'date':rng.choice(dates,n),'segment':rng.choice(['Consumer','Corporate','Home Office'],n),'region':rng.choice(['North','South','East','West'],n),'category':rng.choice(['Furniture','Office Supplies','Technology'],n),'sales':rng.integers(100,20000,n),'discount':rng.choice([0,.1,.2,.3,.45],n)})
df['profit']=df.sales*(rng.uniform(.05,.35,n)-df.discount*.5)
save(df,'03-superstore'); chart(df,'03-superstore','segment','sales')
excel(df,'03-superstore','Superstore Dashboard',{'Sales':round(df.sales.sum()),'Profit':round(df.profit.sum()),'Orders':n},'category','sales')
docs('03-superstore','Superstore Sales Analysis','Segment, region, category and discount-profit analysis (classic superstore-style sample).',
"SELECT segment, SUM(sales) sales, SUM(profit) profit FROM superstore GROUP BY segment;\nSELECT discount, AVG(profit) avg_profit FROM superstore GROUP BY discount ORDER BY discount;\n",
[f"Sample sales ₹{df.sales.sum():,.0f}, profit ₹{df.profit.sum():,.0f}.",f"Best segment by sales: {df.groupby('segment').sales.sum().idxmax()}.",'Deep discounts erode profit - cap discount by category.'],
"Total Sales = SUM(superstore[sales])\nTotal Profit = SUM(superstore[profit])\nProfit Ratio = DIVIDE([Total Profit],[Total Sales])")

#4 payments
months=pd.date_range('2024-01-01',periods=24,freq='MS'); rows=[]
for i,mo in enumerate(months):
 for app in ['UPI App A','UPI App B','Wallet C','NetBanking']:
  tx=int(rng.integers(50000,200000)*(1+i*.03)); rows.append({'month':mo,'app':app,'transactions':tx,'value_crore':round(tx*rng.uniform(.001,.003),2),'success_rate':round(rng.uniform(92,99.5),2),'active_users_lakh':round(tx/rng.uniform(800,1500),2)})
df=pd.DataFrame(rows); save(df,'04-digital-payments'); chart(df,'04-digital-payments','app','transactions')
excel(df,'04-digital-payments','Digital Payments Dashboard',{'Total Transactions':int(df.transactions.sum()),'Total Value (Cr)':round(df.value_crore.sum()),'Avg Success %':round(df.success_rate.mean(),2)},'app','transactions')
docs('04-digital-payments','Digital Payments (UPI-style) Analysis','Monthly transaction volume, value, success rate and growth - PhonePe-style case study on sample data.',
"WITH m AS (SELECT month, SUM(transactions) tx FROM payments GROUP BY month) SELECT *, (tx-LAG(tx) OVER(ORDER BY month))*100.0/LAG(tx) OVER(ORDER BY month) mom_growth_pct FROM m;\nSELECT app, SUM(transactions) tx, AVG(success_rate) success FROM payments GROUP BY app ORDER BY tx DESC;\n",
[f"Sample total transactions {df.transactions.sum():,}.",f"Leading app by volume: {df.groupby('app').transactions.sum().idxmax()}.",'Track success rate alongside volume; growth with falling success hurts trust.'],
"Total Transactions = SUM(payments[transactions])\nTotal Value Cr = SUM(payments[value_crore])\nAvg Success Rate = AVERAGE(payments[success_rate])")

#5 CPI
rows=[]; base={'Food':150,'Fuel':160,'Housing':145,'Clothing':140,'Transport':155}
for i,mo in enumerate(months):
 for cat,b in base.items(): rows.append({'month':mo,'category':cat,'cpi_index':round(b*(1+i*rng.uniform(.002,.008)),2)})
df=pd.DataFrame(rows); save(df,'05-cpi-inflation'); chart(df,'05-cpi-inflation','month','cpi_index','line')
excel(df,'05-cpi-inflation','CPI Inflation Dashboard',{'Categories':5,'Months':24,'Latest Avg CPI':round(df[df.month==df.month.max()].cpi_index.mean(),2)},'category','cpi_index')
docs('05-cpi-inflation','CPI & Inflation Analysis','Consumer price index trends by category (sample index data).',
"SELECT category, AVG(cpi_index) avg_cpi FROM cpi GROUP BY category;\nWITH m AS (SELECT month, AVG(cpi_index) cpi FROM cpi GROUP BY month) SELECT *, (cpi-LAG(cpi,12) OVER(ORDER BY month))*100.0/LAG(cpi,12) OVER(ORDER BY month) yoy_inflation_pct FROM m;\n",
['Food and fuel typically drive headline inflation volatility.','Use YoY change, not index level, to communicate inflation.','Category weights matter for household impact.'],
"Avg CPI = AVERAGE(cpi[cpi_index])\nCPI YoY % = DIVIDE([Avg CPI]-CALCULATE([Avg CPI],DATEADD(Calendar[Date],-12,MONTH)),CALCULATE([Avg CPI],DATEADD(Calendar[Date],-12,MONTH)))")

open(os.path.join(ROOT,'README.md'),'w').write("""# Data Analytics Portfolio - Mohit Panchariya

Portfolio mirroring the Coding Ninjas Data Analytics with GenAI curriculum skills: **Excel, Power BI (DAX, modelling, RLS), SQL (MySQL-style joins/CTEs/window functions), Python (pandas, NumPy, Matplotlib, Seaborn), Statistics & EDA, scikit-learn, Generative AI workflows.**

> All datasets are **sample/synthetic** generated for demonstration and labelled as such. No real customer/company data, no secrets.

## Projects
| # | Project | Skills |
|---|---|---|
| 01 | Retail Sales & Inventory Analytics | SQL, Excel, Power BI, Python EDA |
| 02 | Loan Default Risk Analysis | Statistics, logistic regression, SQL, Excel |
| 03 | Superstore Sales Analysis | Excel pivot-style dashboard, SQL, Power BI |
| 04 | Digital Payments (UPI-style) Analysis | SQL window functions, growth analysis |
| 05 | CPI & Inflation Analysis | Time series, YoY inflation, SQL |

Each project: `data.csv`, `queries.sql`, `analysis.py`, `notebook.ipynb`, `dashboard.xlsx`, `powerbi_dax.md`, `chart.png`, README with insights.

## Skills installed & used
Python: pandas, NumPy, Matplotlib, Seaborn, scikit-learn, openpyxl. Excel dashboards with KPIs, breakdowns, filters. Power BI-ready data models with DAX measures.

## GenAI workflow
Used AI assistance for code scaffolding, insight drafting and documentation, with human verification of calculations - mirroring GenAI-for-analysts module.

## Contact
Mohit Panchariya - Vector Insight Global - support@vectorinsightglobal.com
""")
open(os.path.join(ROOT,'requirements.txt'),'w').write("pandas\nnumpy\nmatplotlib\nseaborn\nscikit-learn\nopenpyxl\n")
open(os.path.join(ROOT,'.gitignore'),'w').write(".venv/\n__pycache__/\n*.pyc\n")
print('built')
