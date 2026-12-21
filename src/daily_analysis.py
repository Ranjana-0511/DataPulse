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

# Extract Date from InvoiceDate
df['Date'] = df['InvoiceDate'].dt.date

# Calculate Daily Sales
daily_sales = (
    df[df['Quantity'] > 0]
    .groupby('Date')['Revenue']
    .sum()
    .reset_index()
)

print("\n===== DAILY SALES ANALYSIS =====")
print(daily_sales.head(10))

print("\nTotal Sales Days:", len(daily_sales))
# Highest and Lowest Sales Days

highest_sales_day = daily_sales.loc[
    daily_sales['Revenue'].idxmax()
]

lowest_sales_day = daily_sales.loc[
    daily_sales['Revenue'].idxmin()
]

print("\n===== SALES PERFORMANCE =====")

print("\nHighest Sales Day:")
print(highest_sales_day)

print("\nLowest Sales Day:")
print(lowest_sales_day)
import matplotlib.pyplot as plt

# Daily Sales Visualization

plt.figure(figsize=(14, 6))

plt.plot(
    daily_sales['Date'],
    daily_sales['Revenue'],
    color='blue',
    linewidth=1
)

plt.title("Daily Sales Revenue Analysis")
plt.xlabel("Date")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("reports/daily_sales.png")
plt.show()

print("Daily Sales Graph Saved Successfully!")
# Save Daily Sales Report

daily_sales.to_csv(
    "reports/daily_sales_report.csv",
    index=False
)

print("\nDAILY SALES REPORT SAVED SUCCESSFULLY!")
print("Saved Location: reports/daily_sales_report.csv")