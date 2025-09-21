import pandas as pd
df = pd.read_csv('CAR DETAILS FROM CAR DEKHO.csv')
df=df.drop_duplicates()
df=df.dropna()
df=pd.get_dummies(df,columns=['fuel','seller_type','transmission','owner'],drop_first=True)