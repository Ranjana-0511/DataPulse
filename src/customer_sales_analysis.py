
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Group sales by customer
customer_sales = (
    df.groupby("CustomerID")["Revenue"]
    .sum()
    .reset_index()
)

# Sort by revenue
customer_sales = customer_sales.sort_values(
    by="Revenue",
    ascending=False
)

# Select top 10 customers
top_10_customers = customer_sales.head(10)

# Save all customer sales
customer_sales.to_csv(
    "reports/customer_sales.csv",
    index=False
)

# Save top 10 customers
top_10_customers.to_csv(
    "reports/top_10_customers.csv",
    index=False
)

# Display results
print("Top 10 Customers by Revenue:")
print(top_10_customers)

print("\nLowest Revenue Customer:")
print(customer_sales.tail(1))
