
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Convert InvoiceDate
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Extract year
df["Year"] = df["InvoiceDate"].dt.year

# Calculate yearly sales
yearly_sales = (
    df.groupby("Year")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Year")
)

# Save report
yearly_sales.to_csv("reports/yearly_sales.csv", index=False)

# Display results
print("Yearly Sales:")
print(yearly_sales)

print("\nHighest Sales Year:")
print(yearly_sales.loc[yearly_sales["Revenue"].idxmax()])

print("\nLowest Sales Year:")
print(yearly_sales.loc[yearly_sales["Revenue"].idxmin()])

print("\nYearly sales analysis completed successfully!")
