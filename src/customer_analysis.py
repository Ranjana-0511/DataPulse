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

# Remove missing Customer IDs and exclude returns
customer_df = df[
    df['CustomerID'].notnull() &
    (df['Quantity'] > 0)
].copy()

# Calculate Total Spending by Customer
customer_spending = (
    customer_df.groupby('CustomerID')['Revenue']
    .sum()
    .sort_values(ascending=False)
)

print("\n===== TOP 10 SPENDING CUSTOMERS =====")
print(customer_spending.head(10))
# Calculate Purchase Frequency

purchase_frequency = (
    customer_df.groupby('CustomerID')['InvoiceNo']
    .nunique()
    .sort_values(ascending=False)
)

print("\n===== TOP 10 FREQUENT CUSTOMERS =====")
print(purchase_frequency.head(10))

import matplotlib.pyplot as plt

# Top 10 Customers by Spending

top_customers = customer_spending.head(10)

plt.figure(figsize=(12, 6))

top_customers.sort_values().plot(
    kind='barh',
    color='skyblue'
)

plt.title("Top 10 Customers by Spending")
plt.xlabel("Total Revenue")
plt.ylabel("Customer ID")

plt.tight_layout()
plt.savefig("reports/top_10_customers.png")
plt.show()

print("Customer Spending Graph Saved Successfully!")
# Top 10 Customers by Purchase Frequency

top_frequent = purchase_frequency.head(10)

plt.figure(figsize=(12, 6))

top_frequent.sort_values().plot(
    kind='barh',
    color='lightgreen'
)

plt.title("Top 10 Customers by Purchase Frequency")
plt.xlabel("Number of Orders")
plt.ylabel("Customer ID")

plt.tight_layout()
plt.savefig("reports/top_10_frequent_customers.png")
plt.show()

print("Purchase Frequency Graph Saved Successfully!")