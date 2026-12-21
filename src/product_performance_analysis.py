import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Remove missing product details
df = df.dropna(subset=["StockCode", "Description"])

# Calculate Revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print("Dataset Loaded Successfully!")

print("\nTotal Transactions:", len(df))
print("Total Unique Products:", df["StockCode"].nunique())
print("Total Revenue:", round(df["Revenue"].sum(), 2))
# Product Sales Analysis

product_sales = (
    df.groupby(["StockCode", "Description"])
    .agg(
        Total_Quantity=("Quantity", "sum"),
        Total_Revenue=("Revenue", "sum")
    )
    .reset_index()
)

# Sort products by revenue
product_sales = product_sales.sort_values(
    "Total_Revenue",
    ascending=False
)

print("\nTop 10 Products by Revenue:")
print(product_sales.head(10))

print("\nTotal Products Analyzed:", len(product_sales))
# Top 10 Product Visualization

top_products = product_sales.head(10)

plt.figure(figsize=(12, 6))

plt.bar(
    top_products["StockCode"].astype(str),
    top_products["Total_Revenue"]
)

plt.title("Top 10 Products by Revenue")
plt.xlabel("Product Stock Code")
plt.ylabel("Total Revenue (£)")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("reports/top_10_product_revenue.png")
plt.show()

print("Top 10 product chart created successfully!")
# Save Product Performance Reports

product_sales.to_csv(
    "reports/product_performance_analysis.csv",
    index=False
)

top_products.to_csv(
    "reports/top_10_products.csv",
    index=False
)

print("Product performance reports saved successfully!")