
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create reports folder
os.makedirs("reports", exist_ok=True)

# 1. Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

print("Dataset Loaded Successfully!")

# 2. Data preparation
df = df.dropna(subset=["StockCode", "Description"]).copy()

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print("\nTotal Transactions:", len(df))
print("Total Unique Products:", df["StockCode"].nunique())

# 3. Calculate product demand
product_demand = (
    df.groupby(["StockCode", "Description"])
    .agg(
        Total_Quantity_Sold=("Quantity", "sum"),
        Total_Revenue=("Revenue", "sum")
    )
    .reset_index()
)

# Sort products by quantity sold
product_demand = product_demand.sort_values(
    by="Total_Quantity_Sold",
    ascending=False
)

top_10_products = product_demand.head(10)
bottom_10_products = product_demand.tail(10)

print("\nTop 10 Products by Quantity Sold:")
print(top_10_products)

print("\nBottom 10 Products by Quantity Sold:")
print(bottom_10_products)

# 4. Create top 10 demand chart
plt.figure(figsize=(12, 6))

plt.bar(
    top_10_products["StockCode"].astype(str),
    top_10_products["Total_Quantity_Sold"]
)

plt.title("Top 10 Products by Quantity Sold")
plt.xlabel("Product Code")
plt.ylabel("Total Quantity Sold")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("reports/top_10_products_by_quantity.png")
plt.show()

print("\nTop 10 product demand chart created successfully!")

# Create bottom 10 demand chart
plt.figure(figsize=(12, 6))

plt.bar(
    bottom_10_products["StockCode"].astype(str),
    bottom_10_products["Total_Quantity_Sold"]
)

plt.title("Bottom 10 Products by Quantity Sold")
plt.xlabel("Product Code")
plt.ylabel("Total Quantity Sold")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("reports/bottom_10_products_by_quantity.png")
plt.show()

print("\nBottom 10 product demand chart created successfully!")

# Save reports
product_demand.to_csv(
    "reports/product_demand_analysis.csv",
    index=False
)

top_10_products.to_csv(
    "reports/top_10_products_by_quantity.csv",
    index=False
)

bottom_10_products.to_csv(
    "reports/bottom_10_products_by_quantity.csv",
    index=False
)

print("\nAll product demand reports saved successfully!")
