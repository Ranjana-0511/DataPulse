
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Group sales by product
product_sales = (
    df.groupby("Description")["Revenue"]
    .sum()
    .reset_index()
)

# Sort by revenue
product_sales = product_sales.sort_values(
    by="Revenue",
    ascending=False
)

# Select top 10 products
top_10_products = product_sales.head(10)

# Save all product sales
product_sales.to_csv(
    "reports/product_sales.csv",
    index=False
)

# Save top 10 products
top_10_products.to_csv(
    "reports/top_10_products.csv",
    index=False
)

# Display results
print("Top 10 Products by Revenue:")
print(top_10_products)

print("\nLowest Revenue Product:")
print(product_sales.tail(1))
