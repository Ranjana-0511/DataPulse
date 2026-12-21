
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

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Identify cancelled invoices
df["InvoiceNo"] = df["InvoiceNo"].astype(str)

cancelled = df[
    df["InvoiceNo"].str.startswith("C")
].copy()

# Identify negative quantity transactions
returns = df[df["Quantity"] < 0].copy()

print("\nTotal Transactions:", len(df))
print("Cancelled Transactions:", len(cancelled))
print("Return Transactions:", len(returns))

# 3. Calculate cancellation and return metrics
cancelled_quantity = abs(cancelled["Quantity"].sum())
cancelled_revenue = abs(cancelled["Revenue"].sum())

returned_quantity = abs(returns["Quantity"].sum())
returned_revenue = abs(returns["Revenue"].sum())

print("\nCancellation Analysis:")
print("Total Cancelled Quantity:", cancelled_quantity)
print("Cancelled Revenue Value: £", round(cancelled_revenue, 2))

print("\nReturn Analysis:")
print("Total Returned Quantity:", returned_quantity)
print("Returned Revenue Value: £", round(returned_revenue, 2))

# Find top 10 cancelled products
cancelled_products = (
    cancelled.groupby(["StockCode", "Description"])
    .agg(
        Cancelled_Quantity=("Quantity", lambda x: abs(x.sum())),
        Cancelled_Transactions=("InvoiceNo", "nunique"),
        Cancelled_Revenue=("Revenue", lambda x: abs(x.sum()))
    )
    .reset_index()
    .sort_values(by="Cancelled_Quantity", ascending=False)
)

top_10_cancelled = cancelled_products.head(10)

print("\nTop 10 Cancelled Products:")
print(top_10_cancelled)

# 4. Create cancellation chart
plt.figure(figsize=(12, 6))

plt.bar(
    top_10_cancelled["StockCode"].astype(str),
    top_10_cancelled["Cancelled_Quantity"]
)

plt.title("Top 10 Cancelled Products")
plt.xlabel("Product Code")
plt.ylabel("Cancelled Quantity")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("reports/top_10_cancelled_products.png")
plt.show()

print("\nCancellation chart created successfully!")

# Create cancellation vs return chart
comparison = pd.DataFrame({
    "Category": ["Cancelled", "Returned"],
    "Quantity": [cancelled_quantity, returned_quantity]
})

plt.figure(figsize=(8, 5))

plt.bar(comparison["Category"], comparison["Quantity"])

plt.title("Cancelled vs Returned Quantity")
plt.xlabel("Category")
plt.ylabel("Quantity")
plt.tight_layout()

plt.savefig("reports/cancellation_return_comparison.png")
plt.show()

print("\nCancellation and return comparison chart created!")

# Save reports
cancelled_products.to_csv(
    "reports/cancelled_product_analysis.csv",
    index=False
)

top_10_cancelled.to_csv(
    "reports/top_10_cancelled_products.csv",
    index=False
)

comparison.to_csv(
    "reports/cancellation_return_comparison.csv",
    index=False
)

print("\nAll cancellation and return reports saved successfully!")
