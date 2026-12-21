import pandas as pd

# Load improved dataset
file_path = "data/processed/online_retail_improved.csv"
df = pd.read_csv(file_path)

# Convert InvoiceDate into datetime format
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

print("DATASET LOADED SUCCESSFULLY!")
print("Dataset Shape:", df.shape)

# Extract Year and Month
df['Year'] = df['InvoiceDate'].dt.year
df['Month'] = df['InvoiceDate'].dt.month
df['Month_Name'] = df['InvoiceDate'].dt.month_name()

print("\n===== TIME DETAILS =====")
print(df[['InvoiceDate', 'Year', 'Month', 'Month_Name']].head())
# Monthly Sales Analysis

df['Revenue'] = df['Quantity'] * df['UnitPrice']

monthly_sales = (
    df[df['Quantity'] > 0]
    .groupby(['Year', 'Month', 'Month_Name'])['Revenue']
    .sum()
    .reset_index()
    .sort_values(['Year', 'Month'])
)

print("\n===== MONTHLY SALES ANALYSIS =====")
print(monthly_sales.to_string(index=False))

import matplotlib.pyplot as plt

# Monthly Sales Visualization

plt.figure(figsize=(12, 6))

plt.bar(
    monthly_sales['Month_Name'],
    monthly_sales['Revenue'],
    color='skyblue'
)

plt.title("Monthly Sales Revenue Analysis")
plt.xlabel("Month")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("reports/monthly_sales.png")
plt.show()

print("Monthly Sales Graph Saved Successfully!")

# Save Monthly Sales Report

monthly_sales.to_csv(
    "reports/monthly_sales_report.csv",
    index=False
)

print("\nMONTHLY SALES REPORT SAVED SUCCESSFULLY!")
print("Saved Location: reports/monthly_sales_report.csv")