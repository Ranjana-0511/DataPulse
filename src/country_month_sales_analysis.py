
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Convert InvoiceDate
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Extract month
df["Month"] = df["InvoiceDate"].dt.month

# Group by country and month
country_month_sales = (
    df.groupby(["Country", "Month"])["Revenue"]
    .sum()
    .reset_index()
    .sort_values(["Country", "Month"])
)

# Save complete report
country_month_sales.to_csv(
    "reports/country_month_sales.csv",
    index=False
)

# Find top 10 countries by total revenue
top_countries = (
    country_month_sales.groupby("Country")["Revenue"]
    .sum()
    .nlargest(10)
    .index
)

top_country_month_sales = country_month_sales[
    country_month_sales["Country"].isin(top_countries)
]

# Save top 10 countries report
top_country_month_sales.to_csv(
    "reports/top_10_country_month_sales.csv",
    index=False
)

print("Top 10 Countries - Monthly Sales:")
print(top_country_month_sales)

print("\nCountry-wise monthly sales analysis completed successfully!")
