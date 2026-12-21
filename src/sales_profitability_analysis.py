
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create reports folder
os.makedirs("reports", exist_ok=True)

# 1. Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

print("Dataset Loaded Successfully!")

# Prepare data
df = df.dropna(subset=["StockCode", "Description"]).copy()

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Remove cancelled invoices and negative quantities
df["InvoiceNo"] = df["InvoiceNo"].astype(str)

sales_df = df[
    (~df["InvoiceNo"].str.startswith("C")) &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()

print("\nTotal Sales Transactions:", len(sales_df))
print("Unique Products:", sales_df["StockCode"].nunique())

# 2. Calculate sales and estimated profitability
total_revenue = sales_df["Revenue"].sum()

# Assumed cost rate: 70% of revenue
cost_rate = 0.70

sales_df["Estimated_Cost"] = sales_df["Revenue"] * cost_rate
sales_df["Estimated_Profit"] = (
    sales_df["Revenue"] - sales_df["Estimated_Cost"]
)

total_cost = sales_df["Estimated_Cost"].sum()
total_profit = sales_df["Estimated_Profit"].sum()

print("\nOverall Sales Analysis:")
print("Total Revenue: £", round(total_revenue, 2))
print("Estimated Cost: £", round(total_cost, 2))
print("Estimated Profit: £", round(total_profit, 2))

print("Estimated Profit Margin:",
      round((total_profit / total_revenue) * 100, 2), "%")

# 3. Product-wise profitability
product_profit = (
    sales_df.groupby(["StockCode", "Description"])
    .agg(
        Total_Quantity=("Quantity", "sum"),
        Total_Revenue=("Revenue", "sum"),
        Estimated_Cost=("Estimated_Cost", "sum"),
        Estimated_Profit=("Estimated_Profit", "sum")
    )
    .reset_index()
    .sort_values(by="Estimated_Profit", ascending=False)
)

top_10_profit = product_profit.head(10)

print("\nTop 10 Products by Estimated Profit:")
print(top_10_profit)

# 4. Create top 10 profit chart
plt.figure(figsize=(12, 6))

plt.bar(
    top_10_profit["StockCode"].astype(str),
    top_10_profit["Estimated_Profit"]
)

plt.title("Top 10 Products by Estimated Profit")
plt.xlabel("Product Code")
plt.ylabel("Estimated Profit (£)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("reports/top_10_products_estimated_profit.png")
plt.show()

print("\nProfit chart created successfully!")

# Revenue vs cost vs profit chart
comparison = pd.DataFrame({
    "Category": ["Revenue", "Estimated Cost", "Estimated Profit"],
    "Amount": [total_revenue, total_cost, total_profit]
})

plt.figure(figsize=(9, 5))

plt.bar(comparison["Category"], comparison["Amount"])

plt.title("Sales Revenue, Estimated Cost and Profit")
plt.xlabel("Category")
plt.ylabel("Amount (£)")
plt.tight_layout()

plt.savefig("reports/sales_profitability_comparison.png")
plt.show()

print("\nSales profitability comparison chart created!")

# Save reports
product_profit.to_csv(
    "reports/product_profitability_analysis.csv",
    index=False
)

top_10_profit.to_csv(
    "reports/top_10_products_estimated_profit.csv",
    index=False
)

comparison.to_csv(
    "reports/sales_profitability_summary.csv",
    index=False
)

print("\nAll profitability reports saved successfully!")
