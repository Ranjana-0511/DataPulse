
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Remove missing CustomerID
df = df.dropna(subset=["CustomerID"])

# Count unique invoices per customer
customer_orders = (
    df.groupby("CustomerID")["InvoiceNo"]
    .nunique()
    .reset_index()
)

customer_orders.columns = [
    "CustomerID",
    "Total_Orders"
]

# Classify customers
customer_orders["Customer_Type"] = customer_orders[
    "Total_Orders"
].apply(
    lambda orders: "One-Time Customer"
    if orders == 1
    else "Repeat Customer"
)

# Count customer types
customer_summary = (
    customer_orders["Customer_Type"]
    .value_counts()
    .reset_index()
)

customer_summary.columns = [
    "Customer_Type",
    "Customer_Count"
]

# Save detailed report
customer_orders.to_csv(
    "reports/repeat_customer_details.csv",
    index=False
)

# Save summary report
customer_summary.to_csv(
    "reports/repeat_customer_summary.csv",
    index=False
)

# Display results
print("Repeat vs One-Time Customer Analysis:")
print(customer_summary)

print("\nTotal Unique Customers:", len(customer_orders))

print("\nRepeat customer analysis completed successfully!")
