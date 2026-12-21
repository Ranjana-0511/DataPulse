
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Convert InvoiceDate
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Extract month
df["Month"] = df["InvoiceDate"].dt.month

# Assign seasons
def get_season(month):
    if month in [12, 1, 2]:
        return "Winter"
    elif month in [3, 4, 5]:
        return "Spring"
    elif month in [6, 7, 8]:
        return "Summer"
    else:
        return "Autumn"

df["Season"] = df["Month"].apply(get_season)

# Calculate seasonal revenue
seasonal_sales = (
    df.groupby("Season")["Revenue"]
    .sum()
    .reindex(["Winter", "Spring", "Summer", "Autumn"])
    .reset_index()
)

# Save report
seasonal_sales.to_csv("reports/seasonal_sales.csv", index=False)

# Display results
print("Seasonal Sales:")
print(seasonal_sales)

print("\nHighest Sales Season:")
print(seasonal_sales.loc[seasonal_sales["Revenue"].idxmax()])

print("\nLowest Sales Season:")
print(seasonal_sales.loc[seasonal_sales["Revenue"].idxmin()])

print("\nSeasonal sales analysis completed successfully!")
