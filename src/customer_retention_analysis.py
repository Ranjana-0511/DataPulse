import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Remove missing CustomerID
df = df.dropna(subset=["CustomerID"])

# Convert InvoiceDate to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Display dataset information
print("Dataset Loaded Successfully!")
print("\nTotal Transactions:", len(df))
print("Total Unique Customers:", df["CustomerID"].nunique())
print("\nDate Range:")
print("Start Date:", df["InvoiceDate"].min())
print("End Date:", df["InvoiceDate"].max())
# Repeat Customer Analysis

customer_orders = (
    df.groupby("CustomerID")["InvoiceNo"]
    .nunique()
    .reset_index()
)

customer_orders.columns = [
    "CustomerID",
    "Total_Orders"
]

# Identify repeat customers
customer_orders["Customer_Type"] = customer_orders[
    "Total_Orders"
].apply(
    lambda x: "Returning Customer" if x > 1 else "One-Time Customer"
)

# Count customer types
print("\nCustomer Retention Analysis:")
print(customer_orders["Customer_Type"].value_counts())

# Calculate returning customer percentage
returning_percentage = (
    (customer_orders["Customer_Type"] == "Returning Customer").sum()
    / len(customer_orders)
) * 100

print("\nReturning Customer Percentage:", round(returning_percentage, 2), "%")
# Customer Retention Visualization

customer_counts = customer_orders["Customer_Type"].value_counts()

plt.figure(figsize=(8, 5))

plt.bar(
    customer_counts.index,
    customer_counts.values
)

plt.title("One-Time vs Returning Customers")
plt.xlabel("Customer Type")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig(
    "reports/customer_retention_comparison.png"
)

plt.show()

print("Customer retention chart created successfully!")
# Save Customer Retention Report

customer_orders.to_csv(
    "reports/customer_retention_analysis.csv",
    index=False
)

print("\nCustomer Retention Report Saved Successfully!")

print("\nTop 10 Returning Customers:")
print(
    customer_orders[
        customer_orders["Customer_Type"] == "Returning Customer"
    ].sort_values(
        "Total_Orders",
        ascending=False
    ).head(10)
)