
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create reports folder
os.makedirs("reports", exist_ok=True)

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

print("Dataset Loaded Successfully!")

# Clean data
df = df.dropna(
    subset=["CustomerID", "InvoiceDate", "InvoiceNo"]
).copy()

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["InvoiceNo"] = df["InvoiceNo"].astype(str)

# Remove cancellations and invalid sales
sales_df = df[
    (~df["InvoiceNo"].str.startswith("C")) &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()

# Calculate revenue
sales_df["Revenue"] = (
    sales_df["Quantity"] * sales_df["UnitPrice"]
)

# Set analysis date as one day after the latest purchase
analysis_date = sales_df["InvoiceDate"].max() + pd.Timedelta(days=1)

print("\nRFM Analysis Date:")
print(analysis_date)

# Calculate RFM metrics
rfm = sales_df.groupby("CustomerID").agg(
    Recency=("InvoiceDate", lambda x: (analysis_date - x.max()).days),
    Frequency=("InvoiceNo", "nunique"),
    Monetary=("Revenue", "sum")
).reset_index()

# Assign RFM scores
# Lower recency days = better score
rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    5,
    labels=[5, 4, 3, 2, 1]
).astype(int)

# Higher frequency = better score
rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# Higher monetary value = better score
rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# Combine scores
rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str) +
    rfm["F_Score"].astype(str) +
    rfm["M_Score"].astype(str)
)

# Create customer segments
def assign_segment(row):
    if row["R_Score"] >= 4 and row["F_Score"] >= 4 and row["M_Score"] >= 4:
        return "Champions"
    elif row["R_Score"] >= 3 and row["F_Score"] >= 3:
        return "Loyal Customers"
    elif row["R_Score"] >= 4:
        return "Recent Customers"
    elif row["R_Score"] <= 2 and row["F_Score"] >= 3:
        return "At Risk"
    else:
        return "Regular Customers"

rfm["Customer_Segment"] = rfm.apply(
    assign_segment,
    axis=1
)

# Sort by monetary value
rfm = rfm.sort_values(
    "Monetary",
    ascending=False
).reset_index(drop=True)

# Display summary
print("\nCustomer RFM Analysis")
print("---------------------")

print("Total Customers:", rfm["CustomerID"].nunique())

print("\nAverage Recency:", round(rfm["Recency"].mean(), 2), "days")
print("Average Frequency:", round(rfm["Frequency"].mean(), 2))
print("Average Monetary Value: £", round(rfm["Monetary"].mean(), 2))

print("\nTop 10 Customers by Monetary Value:")
print(
    rfm[
        ["CustomerID", "Recency", "Frequency", "Monetary", "RFM_Score"]
    ].head(10).to_string(index=False)
)

# Segment summary
segment_summary = rfm.groupby(
    "Customer_Segment"
).agg(
    Customer_Count=("CustomerID", "count"),
    Total_Monetary=("Monetary", "sum"),
    Average_Monetary=("Monetary", "mean")
).reset_index()

segment_summary["Revenue_Contribution_Percentage"] = (
    segment_summary["Total_Monetary"] /
    rfm["Monetary"].sum()
) * 100

print("\nRFM Customer Segment Analysis:")
print(segment_summary.to_string(index=False))

# Save reports
rfm.to_csv(
    "reports/customer_rfm_analysis.csv",
    index=False
)

segment_summary.to_csv(
    "reports/customer_rfm_segment_summary.csv",
    index=False
)

rfm.head(10).to_csv(
    "reports/top_10_rfm_customers.csv",
    index=False
)

# Chart 1: Customer segment distribution
plt.figure(figsize=(10, 6))

plt.bar(
    segment_summary["Customer_Segment"],
    segment_summary["Customer_Count"]
)

plt.title("RFM Customer Segment Distribution")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(
    "reports/rfm_customer_segment_distribution.png"
)

plt.close()

print("\nRFM segment distribution chart created successfully!")

# Chart 2: Revenue contribution by segment
plt.figure(figsize=(10, 6))

plt.bar(
    segment_summary["Customer_Segment"],
    segment_summary["Revenue_Contribution_Percentage"]
)

plt.title("RFM Revenue Contribution by Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Revenue Contribution (%)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(
    "reports/rfm_revenue_contribution.png"
)

plt.close()

print("RFM revenue contribution chart created successfully!")

# Chart 3: Top 10 RFM customers
top_10 = rfm.head(10).sort_values("Monetary")

plt.figure(figsize=(10, 6))

plt.barh(
    top_10["CustomerID"].astype(str),
    top_10["Monetary"]
)

plt.title("Top 10 Customers by RFM Monetary Value")
plt.xlabel("Monetary Value (£)")
plt.ylabel("Customer ID")
plt.tight_layout()

plt.savefig(
    "reports/top_10_rfm_customers.png"
)

plt.close()

print("Top 10 RFM customers chart created successfully!")

print("\nAll Day 67 RFM analysis reports saved successfully!")
