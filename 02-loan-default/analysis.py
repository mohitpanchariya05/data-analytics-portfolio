import pandas as pd, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, seaborn as sns
df=pd.read_csv('data.csv')
print(df.shape); print(df.info()); print(df.describe(include='all').T)
print('Missing:\n',df.isna().sum())
print(df.head())

from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score
X=df[['age','monthly_income','loan_amount','credit_score']]; y=df['defaulted']
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42)
model=LogisticRegression(max_iter=1000).fit(Xtr,ytr)
print('AUC',roc_auc_score(yte,model.predict_proba(Xte)[:,1]))
