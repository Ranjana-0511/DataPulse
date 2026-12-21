import pandas as pd
import os
# Load original dataset
file_path = "data/raw/Online Retail.xlsx"
df = pd.read_excel(file_path)

# Display dataset information
print("Original Dataset Shape:", df.shape)
print("Dataset loaded successfully!")
# Create a separate copy for cleaning
cleaned_df = df.copy()

print("Original Dataset Rows:", len(df))
print("Cleaning Dataset Rows:", len(cleaned_df))
# Remove exact duplicate records
cleaned_df = cleaned_df.drop_duplicates()

print("\nDUPLICATE REMOVAL:")
print("Rows Before Cleaning:", len(df))
print("Rows After Cleaning:", len(cleaned_df))
print("Duplicates Removed:", len(df) - len(cleaned_df))
# Investigate missing descriptions
missing_description = cleaned_df['Description'].isnull()

print("\nMISSING DESCRIPTION ANALYSIS:")
print("Missing Description Rows:", missing_description.sum())
print("Unique StockCodes:", cleaned_df.loc[missing_description, 'StockCode'].nunique())
# Check whether missing descriptions have matching StockCodes
missing_codes = cleaned_df.loc[
    cleaned_df['Description'].isnull(), 'StockCode'
]

available_descriptions = cleaned_df[
    cleaned_df['Description'].notnull()
]

matching_codes = available_descriptions[
    available_descriptions['StockCode'].isin(missing_codes)
]

print("\nDESCRIPTION RECOVERY ANALYSIS:")
print("Matching Records Found:", len(matching_codes))
print("Matching StockCodes:", matching_codes['StockCode'].nunique())
# Check description consistency by StockCode
description_counts = (
    available_descriptions.groupby('StockCode')['Description'].nunique()
)

print("\nDESCRIPTION CONSISTENCY:")
print("StockCodes with one description:",
      (description_counts == 1).sum())

print("StockCodes with multiple descriptions:",
      (description_counts > 1).sum())
# Recover descriptions for unambiguous StockCodes
safe_descriptions = description_counts[description_counts == 1].index

description_mapping = (
    available_descriptions[
        available_descriptions['StockCode'].isin(safe_descriptions)
    ]
    .drop_duplicates('StockCode')
    .set_index('StockCode')['Description']
)

cleaned_df['Description'] = cleaned_df['Description'].fillna(
    cleaned_df['StockCode'].map(description_mapping)
)

print("\nAFTER DESCRIPTION RECOVERY:")
print("Remaining Missing Descriptions:",
      cleaned_df['Description'].isnull().sum())
# Analyze missing CustomerID
print("\nCUSTOMER ID ANALYSIS:")
print("Missing CustomerID:",
      cleaned_df['CustomerID'].isnull().sum())

print("Available CustomerID:",
      cleaned_df['CustomerID'].notnull().sum())

# Analyze Quantity values
print("\nQUANTITY ANALYSIS:")
print("Negative Quantity:",
      (cleaned_df['Quantity'] < 0).sum())

print("Zero Quantity:",
      (cleaned_df['Quantity'] == 0).sum())

print("Positive Quantity:",
      (cleaned_df['Quantity'] > 0).sum())
# Analyze UnitPrice values
print("\nUNIT PRICE ANALYSIS:")
print("Negative UnitPrice:",
      (cleaned_df['UnitPrice'] < 0).sum())

print("Zero UnitPrice:",
      (cleaned_df['UnitPrice'] == 0).sum())

print("Positive UnitPrice:",
      (cleaned_df['UnitPrice'] > 0).sum())
# Final cleaning summary
print("\nFINAL CLEANING SUMMARY:")
print("Original Rows:", len(df))
print("Cleaned Rows:", len(cleaned_df))
print("Duplicate Rows Removed:", len(df) - len(cleaned_df))
print("Missing Descriptions:", cleaned_df['Description'].isnull().sum())
print("Missing CustomerIDs:", cleaned_df['CustomerID'].isnull().sum())
print("Negative Quantities:",
      (cleaned_df['Quantity'] < 0).sum())
print("Zero UnitPrices:",
      (cleaned_df['UnitPrice'] == 0).sum())
print("Negative UnitPrices:",
      (cleaned_df['UnitPrice'] < 0).sum())
# Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_path = "data/processed/online_retail_cleaned.csv"

cleaned_df.to_csv(output_path, index=False)

print("\nCLEANED DATASET SAVED SUCCESSFULLY!")
print("Saved Location:", output_path)
# Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_path = "data/processed/online_retail_cleaned.csv"

cleaned_df.to_csv(output_path, index=False)

print("\nCLEANED DATASET SAVED SUCCESSFULLY!")
print("Saved Location:", output_path)