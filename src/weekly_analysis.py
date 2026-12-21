import pandas as pd

# Load improved dataset
file_path = "data/processed/online_retail_improved.csv"
df = pd.read_csv(file_path)

# Convert InvoiceDate into datetime format
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

print("DATASET LOADED SUCCESSFULLY!")
print("Dataset Shape:", df.shape)

print("\nFIRST 5 RECORDS:")
print(df.head())
# Calculate Sales Revenue

df['Revenue'] = df['Quantity'] * df['UnitPrice']

# Extract Week from InvoiceDate
df['Week'] = df['InvoiceDate'].dt.to_period('W')

# Calculate Weekly Sales
weekly_sales = (
    df[df['Quantity'] > 0]
    .groupby('Week')['Revenue']
    .sum()
    .reset_index()
)

print("\n===== WEEKLY SALES ANALYSIS =====")
print(weekly_sales.head(10))

print("\nTotal Sales Weeks:", len(weekly_sales))
# Highest and Lowest Sales Weeks

highest_week = weekly_sales.loc[
    weekly_sales['Revenue'].idxmax()
]

lowest_week = weekly_sales.loc[
    weekly_sales['Revenue'].idxmin()
]

print("\n===== WEEKLY SALES PERFORMANCE =====")

print("\nHighest Sales Week:")
print(highest_week)

print("\nLowest Sales Week:")
print(lowest_week)
import matplotlib.pyplot as plt

# Weekly Sales Visualization

plt.figure(figsize=(14, 6))

plt.plot(
    weekly_sales['Week'].astype(str),
    weekly_sales['Revenue'],
    color='green',
    linewidth=1
)

plt.title("Weekly Sales Revenue Analysis")
plt.xlabel("Week")
plt.ylabel("Total Revenue")
plt.xticks(rotation=90)

plt.tight_layout()
plt.savefig("reports/weekly_sales.png")
plt.show()

print("Weekly Sales Graph Saved Successfully!")
# Save Weekly Sales Report

weekly_sales.to_csv(
    "reports/weekly_sales_report.csv",
    index=False
)

print("\nWEEKLY SALES REPORT SAVED SUCCESSFULLY!")
print("Saved Location: reports/weekly_sales_report.csv")