
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Calculate Revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Convert InvoiceDate
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Extract invoice month
df["Invoice_Month"] = df["InvoiceDate"].dt.month

# Group sales by invoice month
monthly_sales = df.groupby("Invoice_Month")["Revenue"].sum().reset_index()

# Sort by month
monthly_sales = monthly_sales.sort_values("Invoice_Month")

# Save report
monthly_sales.to_csv(
    "reports/invoice_month_sales.csv",
    index=False
)

# Display results
print("Sales by Invoice Month:")
print(monthly_sales)

print("\nHighest Sales Month:")
print(monthly_sales.loc[monthly_sales["Revenue"].idxmax()])

print("\nLowest Sales Month:")
print(monthly_sales.loc[monthly_sales["Revenue"].idxmin()])

print("\nInvoice month analysis completed successfully!")
