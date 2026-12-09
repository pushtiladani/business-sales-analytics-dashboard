import pandas as pd

data = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

print(data.head())
print(data.shape)
print(data.columns)
print("Total Sales:", data["Sales"].sum())

print("Total Profit:", data["Profit"].sum())

print("Total Orders:", data["Order ID"].nunique())
category_sales = data.groupby("Category")["Sales"].sum()

print(category_sales)
category_profit = data.groupby("Category")["Profit"].sum()

print(category_profit)
top_products = (
    data.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print(top_products)
print(data.info())
print(data.isnull().sum())
print("Duplicate Rows:", data.duplicated().sum())
data["Order Date"] = pd.to_datetime(data["Order Date"])

data["Ship Date"] = pd.to_datetime(data["Ship Date"])

print(data[["Order Date", "Ship Date"]].dtypes)
print(data[["Sales", "Profit", "Quantity", "Discount"]].describe())
loss_data = data.sort_values(
    by="Profit",
    ascending=True
)

print(loss_data[["Product Name", "Sales", "Discount", "Profit"]].head(5))
discount_analysis = data.groupby("Discount")["Profit"].mean()

print(discount_analysis)
import matplotlib.pyplot as plt

discount_analysis.plot(kind="bar")

plt.title("Average Profit by Discount")
plt.xlabel("Discount")
plt.ylabel("Average Profit")
plt.show()
subcategory_profit = data.groupby("Sub-Category")["Profit"].sum()

print(subcategory_profit.sort_values())
subcategory_profit = data.groupby("Sub-Category")["Profit"].sum()

print(subcategory_profit.sort_values())
subcategory_profit.sort_values().plot(kind="barh")

plt.title("Profit by Product Sub-Category")
plt.xlabel("Total Profit")
plt.ylabel("Sub-Category")
plt.axvline(0)
plt.show()
region_analysis = data.groupby("Region")[["Sales", "Profit"]].sum()

print(region_analysis)
segment_analysis = data.groupby("Segment")[["Sales", "Profit"]].sum()

print(segment_analysis)
data["Month"] = data["Order Date"].dt.to_period("M")

monthly_sales = data.groupby("Month")["Sales"].sum()

print(monthly_sales.head(12))
monthly_sales.plot(kind="line", marker="o", figsize=(12, 5))

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.grid(True)
plt.show()
data["Year"] = data["Order Date"].dt.year

yearly_sales = data.groupby("Year")["Sales"].sum()

print(yearly_sales)
yearly_profit = data.groupby("Year")["Profit"].sum()

print(yearly_profit)