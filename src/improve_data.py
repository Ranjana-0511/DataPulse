import pandas as pd
import os

# Load cleaned dataset
file_path = "data/processed/online_retail_cleaned.csv"

df = pd.read_csv(file_path)

print("DATASET LOADED SUCCESSFULLY!")
print("Original Dataset Shape:", df.shape)

# Create a separate copy for improvement
improved_df = df.copy()

print("Working Copy Created Successfully!")

# Identify Data Quality Issues
print("\n===== DATA QUALITY ISSUES =====")

print("Missing Descriptions:",
      improved_df['Description'].isnull().sum())

print("Missing Customer IDs:",
      improved_df['CustomerID'].isnull().sum())

print("Negative Unit Prices:",
      (improved_df['UnitPrice'] < 0).sum())

print("Zero Unit Prices:",
      (improved_df['UnitPrice'] == 0).sum())

print("Zero Quantities:",
      (improved_df['Quantity'] == 0).sum())
# Handle Missing Descriptions
print("\n===== MISSING DESCRIPTION HANDLING =====")

missing_before = improved_df['Description'].isnull().sum()

# Find StockCodes with only one known description
description_counts = (
    improved_df.dropna(subset=['Description'])
    .groupby('StockCode')['Description']
    .nunique()
)

safe_codes = description_counts[
    description_counts == 1
].index

# Create safe description mapping
description_mapping = (
    improved_df.dropna(subset=['Description'])
    .loc[lambda x: x['StockCode'].isin(safe_codes)]
    .drop_duplicates('StockCode')
    .set_index('StockCode')['Description']
)

# Recover missing descriptions
improved_df['Description'] = improved_df['Description'].fillna(
    improved_df['StockCode'].map(description_mapping)
)

missing_after = improved_df['Description'].isnull().sum()

print("Missing Before:", missing_before)
print("Missing After:", missing_after)
print("Descriptions Recovered:", missing_before - missing_after)
# Identify Negative Unit Prices
print("\n===== NEGATIVE UNIT PRICE HANDLING =====")

negative_price_rows = improved_df[
    improved_df['UnitPrice'] < 0
]

print("Negative Price Records:",
      len(negative_price_rows))

print("\nNegative Price Details:")
print(negative_price_rows[
    ['InvoiceNo', 'StockCode', 'Quantity', 'UnitPrice']
])

# Create separate investigation dataset
negative_price_rows.to_csv(
    "reports/negative_price_records.csv",
    index=False
)

print("\nNegative Price Records Saved for Investigation!")

# Handle Missing Customer IDs
print("\n===== CUSTOMER ID HANDLING =====")

missing_customer_rows = improved_df[
    improved_df['CustomerID'].isnull()
]

print("Missing Customer IDs:",
      len(missing_customer_rows))

# Save records separately for investigation
missing_customer_rows.to_csv(
    "reports/missing_customer_records.csv",
    index=False
)

print("Missing Customer Records Saved Successfully!")
# Save Improved Dataset
print("\n===== SAVING IMPROVED DATASET =====")

os.makedirs("data/processed", exist_ok=True)

output_path = "data/processed/online_retail_improved.csv"

improved_df.to_csv(output_path, index=False)

print("Improved Dataset Saved Successfully!")
print("Saved Location:", output_path)
print("Improved Dataset Shape:", improved_df.shape)
# Compare Before and After Improvement
print("\n===== BEFORE AND AFTER COMPARISON =====")

original_df = pd.read_csv(
    "data/processed/online_retail_cleaned.csv"
)

print("Original Rows:", len(original_df))
print("Improved Rows:", len(improved_df))

print("\nMISSING VALUES COMPARISON:")

print("Original Missing Descriptions:",
      original_df['Description'].isnull().sum())

print("Improved Missing Descriptions:",
      improved_df['Description'].isnull().sum())

print("Original Missing Customer IDs:",
      original_df['CustomerID'].isnull().sum())

print("Improved Missing Customer IDs:",
      improved_df['CustomerID'].isnull().sum())

# Generate Data Improvement Report
print("\n===== DATA IMPROVEMENT REPORT =====")

improvement_report = pd.DataFrame({
    "Metric": [
        "Total Rows",
        "Missing Descriptions",
        "Missing Customer IDs",
        "Negative Unit Prices"
    ],
    "Before Improvement": [
        len(original_df),
        original_df['Description'].isnull().sum(),
        original_df['CustomerID'].isnull().sum(),
        (original_df['UnitPrice'] < 0).sum()
    ],
    "After Improvement": [
        len(improved_df),
        improved_df['Description'].isnull().sum(),
        improved_df['CustomerID'].isnull().sum(),
        (improved_df['UnitPrice'] < 0).sum()
    ]
})

print(improvement_report)

improvement_report.to_csv(
    "reports/data_improvement_report.csv",
    index=False
)

print("\nDATA IMPROVEMENT REPORT SAVED SUCCESSFULLY!")