
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Convert InvoiceDate
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Extract week of month
df["Week_of_Month"] = ((df["InvoiceDate"].dt.day - 1) // 7) + 1

# Calculate sales by week of month
weekly_sales = (
    df.groupby("Week_of_Month")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Week_of_Month")
)

# Save report
weekly_sales.to_csv(
    "reports/week_of_month_sales.csv",
    index=False
)

# Display results
print("Sales by Week of Month:")
print(weekly_sales)

print("\nHighest Sales Week:")
print(weekly_sales.loc[weekly_sales["Revenue"].idxmax()])

print("\nLowest Sales Week:")
print(weekly_sales.loc[weekly_sales["Revenue"].idxmin()])

print("\nWeek of month analysis completed successfully!")
