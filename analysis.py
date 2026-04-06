import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("data/superstore.csv")
print("\nFirst 5 rows:")
print(df.head())
print("\nInfo:")
print(df.info())
print("\nSummary:")
print(df.describe())
print("\nTotal Sales:", df["Sales"].sum())
category_sales = df.groupby("Category")["Sales"].sum()

print("\nSales by Category:")
print(category_sales)

category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.show()
category_profit = df.groupby("Category")["Profit"].sum()

print("\nProfit by Category:")
print(category_profit)

category_profit.plot(kind="bar")
plt.title("Profit by Category")
plt.show()

region_sales = df.groupby("Region")["Sales"].sum()

region_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Sales by Region")
plt.ylabel("")
plt.show()
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%m/%d/%Y", errors="coerce")
df["Month"] = df["Order Date"].dt.month

df.groupby("Month")["Sales"].sum().plot(kind="line")
plt.title("Monthly Sales Trend")
plt.show()