
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Convert InvoiceDate to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Extract date
df["Date"] = df["InvoiceDate"].dt.date

# Calculate daily sales
daily_sales = df.groupby("Date")["Revenue"].sum().reset_index()

# Rename column
daily_sales.columns = ["Date", "Daily_Revenue"]

# Save CSV file
daily_sales.to_csv("reports/daily_sales.csv", index=False)

# Display results
print(daily_sales)

# Find highest and lowest sales days
print("\nHighest Sales Day:")
print(daily_sales.loc[daily_sales["Daily_Revenue"].idxmax()])

print("\nLowest Sales Day:")
print(daily_sales.loc[daily_sales["Daily_Revenue"].idxmin()])
