
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Convert InvoiceDate to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Extract hour
df["Hour"] = df["InvoiceDate"].dt.hour

# Calculate hourly revenue
hourly_sales = (
    df.groupby("Hour")["Revenue"]
    .sum()
    .reset_index()
)

# Sort by hour
hourly_sales = hourly_sales.sort_values("Hour")

# Save results
hourly_sales.to_csv(
    "reports/hourly_sales.csv",
    index=False
)

# Display results
print("Sales by Hour:")
print(hourly_sales)

# Highest sales hour
print("\nHighest Sales Hour:")
print(hourly_sales.loc[hourly_sales["Revenue"].idxmax()])

# Lowest sales hour
print("\nLowest Sales Hour:")
print(hourly_sales.loc[hourly_sales["Revenue"].idxmin()])
