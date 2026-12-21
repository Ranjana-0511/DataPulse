
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Group sales by country
country_sales = df.groupby("Country")["Revenue"].sum().reset_index()

# Sort by revenue
country_sales = country_sales.sort_values(
    by="Revenue",
    ascending=False
)

# Get top 10 countries
top_10_countries = country_sales.head(10)

# Save all country sales
country_sales.to_csv(
    "reports/country_sales.csv",
    index=False
)

# Save top 10 countries
top_10_countries.to_csv(
    "reports/top_10_countries.csv",
    index=False
)

# Display results
print("Top 10 Countries by Revenue:")
print(top_10_countries)

print("\nLowest Revenue Country:")
print(country_sales.tail(1))
