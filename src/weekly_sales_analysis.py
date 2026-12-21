
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Convert InvoiceDate to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Extract week
df["Week"] = df["InvoiceDate"].dt.to_period("W").astype(str)

# Calculate weekly revenue
weekly_sales = df.groupby("Week")["Revenue"].sum().reset_index()

# Rename columns
weekly_sales.columns = ["Week", "Weekly_Revenue"]

# Save output
weekly_sales.to_csv("reports/weekly_sales.csv", index=False)

# Display results
print(weekly_sales)

# Highest sales week
print("\nHighest Sales Week:")
print(weekly_sales.loc[weekly_sales["Weekly_Revenue"].idxmax()])

# Lowest sales week
print("\nLowest Sales Week:")
print(weekly_sales.loc[weekly_sales["Weekly_Revenue"].idxmin()])
