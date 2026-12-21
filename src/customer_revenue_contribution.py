import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Remove missing CustomerID
df = df.dropna(subset=["CustomerID"])

# Calculate Revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Display dataset information
print("Dataset Loaded Successfully!")

print("\nTotal Transactions:", len(df))
print("Total Unique Customers:", df["CustomerID"].nunique())

print("\nTotal Revenue:", round(df["Revenue"].sum(), 2))
# Customer Revenue Analysis

customer_revenue = (
    df.groupby("CustomerID")["Revenue"]
    .sum()
    .reset_index()
)

customer_revenue.columns = [
    "CustomerID",
    "Total_Revenue"
]

customer_revenue = customer_revenue.sort_values(
    "Total_Revenue",
    ascending=False
)

print("\nTop 10 Customers by Revenue:")
print(customer_revenue.head(10))
# Top 10 Revenue Customers Chart

top_10 = customer_revenue.head(10)

plt.figure(figsize=(10, 6))

plt.bar(
    top_10["CustomerID"].astype(str),
    top_10["Total_Revenue"]
)

plt.title("Top 10 Customers by Revenue")
plt.xlabel("Customer ID")
plt.ylabel("Total Revenue (£)")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("reports/top_10_customer_revenue.png")
plt.show()

print("Top 10 customer revenue chart created successfully!")
# Save Customer Revenue Report

customer_revenue.to_csv(
    "reports/customer_revenue_analysis.csv",
    index=False
)

top_10.to_csv(
    "reports/top_10_customer_revenue.csv",
    index=False
)

print("Customer revenue reports saved successfully!")