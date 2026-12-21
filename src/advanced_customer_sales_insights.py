
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create reports folder
os.makedirs("reports", exist_ok=True)

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

print("Dataset Loaded Successfully!")

# Clean data
df = df.dropna(subset=["CustomerID", "InvoiceDate"]).copy()

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["InvoiceNo"] = df["InvoiceNo"].astype(str)

# Keep only valid sales transactions
sales_df = df[
    (~df["InvoiceNo"].str.startswith("C")) &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()

# Calculate revenue
sales_df["Revenue"] = (
    sales_df["Quantity"] * sales_df["UnitPrice"]
)

# Customer-level analysis
customer_analysis = sales_df.groupby("CustomerID").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Transactions=("InvoiceNo", "nunique"),
    Total_Quantity=("Quantity", "sum"),
    Last_Purchase=("InvoiceDate", "max")
).reset_index()

# Average order value
customer_analysis["Average_Order_Value"] = (
    customer_analysis["Total_Revenue"] /
    customer_analysis["Total_Transactions"]
)

# Customer segmentation using revenue
customer_analysis["Customer_Segment"] = pd.cut(
    customer_analysis["Total_Revenue"],
    bins=[-1, 1000, 5000, float("inf")],
    labels=["Low Value", "Medium Value", "High Value"]
)

# Sort customers by revenue
customer_analysis = customer_analysis.sort_values(
    "Total_Revenue",
    ascending=False
).reset_index(drop=True)

# Display summary
print("\nAdvanced Customer Sales Insights")
print("--------------------------------")

print("Total Customers:", customer_analysis["CustomerID"].nunique())

print(
    "Total Revenue: £",
    round(customer_analysis["Total_Revenue"].sum(), 2)
)

print(
    "Average Customer Revenue: £",
    round(customer_analysis["Total_Revenue"].mean(), 2)
)

print(
    "Average Transactions per Customer:",
    round(customer_analysis["Total_Transactions"].mean(), 2)
)

print("\nTop 10 Customers by Revenue:")
print(
    customer_analysis[
        ["CustomerID", "Total_Revenue", "Total_Transactions"]
    ].head(10).to_string(index=False)
)

# Segment analysis
segment_analysis = customer_analysis.groupby(
    "Customer_Segment",
    observed=False
).agg(
    Customer_Count=("CustomerID", "count"),
    Total_Revenue=("Total_Revenue", "sum"),
    Average_Revenue=("Total_Revenue", "mean")
).reset_index()

segment_analysis["Revenue_Contribution_Percentage"] = (
    segment_analysis["Total_Revenue"] /
    customer_analysis["Total_Revenue"].sum()
) * 100

print("\nCustomer Segment Performance:")
print(segment_analysis.to_string(index=False))

# Save CSV reports
customer_analysis.to_csv(
    "reports/advanced_customer_sales_analysis.csv",
    index=False
)

segment_analysis.to_csv(
    "reports/advanced_customer_segment_analysis.csv",
    index=False
)

customer_analysis.head(10).to_csv(
    "reports/advanced_top_10_customers.csv",
    index=False
)

# Chart 1: Top 10 customers by revenue
top_customers = customer_analysis.head(10).sort_values(
    "Total_Revenue"
)

plt.figure(figsize=(11, 6))

plt.barh(
    top_customers["CustomerID"].astype(str),
    top_customers["Total_Revenue"]
)

plt.title("Top 10 Customers by Revenue")
plt.xlabel("Total Revenue (£)")
plt.ylabel("Customer ID")
plt.grid(axis="x")
plt.tight_layout()

plt.savefig(
    "reports/advanced_top_10_customers.png"
)

plt.close()

print("\nTop customer chart created successfully!")

# Chart 2: Customer segment count
plt.figure(figsize=(9, 6))

plt.bar(
    segment_analysis["Customer_Segment"].astype(str),
    segment_analysis["Customer_Count"]
)

plt.title("Customer Segment Distribution")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.tight_layout()

plt.savefig(
    "reports/advanced_customer_segment_distribution.png"
)

plt.close()

print("Customer segment chart created successfully!")

# Chart 3: Revenue contribution by segment
plt.figure(figsize=(9, 6))

plt.bar(
    segment_analysis["Customer_Segment"].astype(str),
    segment_analysis["Revenue_Contribution_Percentage"]
)

plt.title("Revenue Contribution by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Revenue Contribution (%)")
plt.tight_layout()

plt.savefig(
    "reports/advanced_customer_revenue_contribution.png"
)

plt.close()

print("Customer revenue contribution chart created successfully!")

print("\nAll Day 66 customer analysis reports saved successfully!")
