
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create reports folder if it does not exist
os.makedirs("reports", exist_ok=True)

# 1. Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

print("Dataset Loaded Successfully!")

# 2. Data preparation
df = df.dropna(subset=["StockCode", "Description"]).copy()

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Extract month
df["Month"] = df["InvoiceDate"].dt.to_period("M").astype(str)

print("\nTotal Transactions:", len(df))
print("Total Products:", df["StockCode"].nunique())

# 3. Monthly product revenue analysis
monthly_product_sales = (
    df.groupby(["Month", "StockCode", "Description"])
    .agg(
        Total_Quantity=("Quantity", "sum"),
        Total_Revenue=("Revenue", "sum")
    )
    .reset_index()
)

monthly_product_sales = monthly_product_sales.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\nTop 10 Product-Month Sales:")
print(monthly_product_sales.head(10))

# 4. Identify top 10 products by total revenue
product_revenue = (
    df.groupby(["StockCode", "Description"])["Revenue"]
    .sum()
    .reset_index()
    .sort_values(by="Revenue", ascending=False)
)

top_10_products = product_revenue.head(10)

print("\nTop 10 Products by Revenue:")
print(top_10_products)

# Create chart for top 10 products
plt.figure(figsize=(12, 6))

plt.bar(
    top_10_products["StockCode"].astype(str),
    top_10_products["Revenue"]
)

plt.title("Top 10 Products by Revenue")
plt.xlabel("Product Code")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("reports/top_10_products_sales_trend.png")
plt.show()

print("\nChart created successfully!")

# Save reports
monthly_product_sales.to_csv(
    "reports/monthly_product_sales.csv",
    index=False
)

top_10_products.to_csv(
    "reports/top_10_products_by_revenue.csv",
    index=False
)

print("\nAll reports saved successfully!")
