
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Convert InvoiceDate to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Extract day of the week
df["Day"] = df["InvoiceDate"].dt.day_name()

# Group revenue by day
weekday_sales = (
    df.groupby("Day")["Revenue"]
    .sum()
    .reset_index()
)

# Arrange days in calendar order
day_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

weekday_sales["Day"] = pd.Categorical(
    weekday_sales["Day"],
    categories=day_order,
    ordered=True
)

weekday_sales = weekday_sales.sort_values("Day")

# Save results
weekday_sales.to_csv(
    "reports/weekday_sales.csv",
    index=False
)

# Display results
print("Sales by Day of Week:")
print(weekday_sales)

# Highest sales day
print("\nHighest Sales Day:")
print(weekday_sales.loc[weekday_sales["Revenue"].idxmax()])

# Lowest sales day
print("\nLowest Sales Day:")
print(weekday_sales.loc[weekday_sales["Revenue"].idxmin()])
