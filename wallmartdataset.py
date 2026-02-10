import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('Walmart_Beginner_Dataset.csv')

print("First 5 rows of the dataset:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\n Total Weekly Sales:")
print(df['Weekly_Sales'].sum())

print("\n Average Sales Per Store:")
print(df.groupby('Store')['Weekly_Sales'].mean())

print("\n Top 5 Sales Records:")
print(df.sort_values(by='Weekly_Sales', ascending=False).head())

sales_by_store = df.groupby('Store')['Weekly_Sales'].sum()

plt.figure(figsize=(12, 6))
sales_by_store.plot(kind='bar')
plt.title('Total Sales by Store')
plt.xlabel('Store')
plt.ylabel('Total Sales')
plt.show()