
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Remove rows without CustomerID
df = df.dropna(subset=["CustomerID"])

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Calculate invoice value for each customer
invoice_sales = (
    df.groupby(["CustomerID", "InvoiceNo"])["Revenue"]
    .sum()
    .reset_index()
)

# Calculate average order value per customer
customer_aov = (
    invoice_sales.groupby("CustomerID")["Revenue"]
    .mean()
    .reset_index()
)

customer_aov.columns = [
    "CustomerID",
    "Average_Order_Value"
]

# Sort by average order value
customer_aov = customer_aov.sort_values(
    "Average_Order_Value",
    ascending=False
)

# Save report
customer_aov.to_csv(
    "reports/customer_average_order_value.csv",
    index=False
)

# Display top 10 customers
print("Top 10 Customers by Average Order Value:")
print(customer_aov.head(10))

print("\nCustomer average order value analysis completed successfully!")
