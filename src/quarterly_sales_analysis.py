
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Calculate Revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Convert InvoiceDate
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Extract quarter
df["Quarter"] = df["InvoiceDate"].dt.quarter

# Group sales by quarter
quarterly_sales = (
    df.groupby("Quarter")["Revenue"]
    .sum()
    .reset_index()
)

# Sort by quarter
quarterly_sales = quarterly_sales.sort_values("Quarter")

# Save report
quarterly_sales.to_csv(
    "reports/quarterly_sales.csv",
    index=False
)

# Display results
print("Quarterly Sales:")
print(quarterly_sales)

print("\nHighest Sales Quarter:")
print(quarterly_sales.loc[quarterly_sales["Revenue"].idxmax()])

print("\nLowest Sales Quarter:")
print(quarterly_sales.loc[quarterly_sales["Revenue"].idxmin()])

print("\nQuarterly sales analysis completed successfully!")
