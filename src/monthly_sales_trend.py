
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Convert InvoiceDate to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Extract month
df["Month"] = df["InvoiceDate"].dt.to_period("M")

# Calculate monthly revenue
monthly_sales = df.groupby("Month")["Revenue"].sum().reset_index()

# Convert Month to string
monthly_sales["Month"] = monthly_sales["Month"].astype(str)

# Calculate monthly growth percentage
monthly_sales["Growth_Percentage"] = (
    monthly_sales["Revenue"].pct_change() * 100
)

# Rename column
monthly_sales.columns = [
    "Month",
    "Monthly_Revenue",
    "Growth_Percentage"
]

# Save output
monthly_sales.to_csv(
    "reports/monthly_sales_trend.csv",
    index=False
)

# Display results
print(monthly_sales)

# Highest sales month
print("\nHighest Sales Month:")
print(
    monthly_sales.loc[
        monthly_sales["Monthly_Revenue"].idxmax()
    ]
)

# Lowest sales month
print("\nLowest Sales Month:")
print(
    monthly_sales.loc[
        monthly_sales["Monthly_Revenue"].idxmin()
    ]
)
