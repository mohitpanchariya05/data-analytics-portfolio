import pandas as pd, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, seaborn as sns
df=pd.read_csv('data.csv')
print(df.shape); print(df.info()); print(df.describe(include='all').T)
print('Missing:\n',df.isna().sum())
print(df.head())
