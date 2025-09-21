import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
df = pd.read_csv('CAR DETAILS FROM CAR DEKHO.csv')

#Price distribution
plt.figure(figsize=(8,4))
sns.histplot(df['selling_price'],kde=True)
plt.title('Selling Price Distribution')
plt.show()

#Age effect
plt.figure(figsize=(8,4))
sns.scatterplot(x='year',y='selling_price',data=df)
plt.title('Price vs Year')
plt.show()