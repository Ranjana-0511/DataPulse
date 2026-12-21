import pandas as pd

# Load cleaned dataset
file_path = "data/processed/online_retail_cleaned.csv"

df = pd.read_csv(file_path)

print("DATASET LOADED SUCCESSFULLY!")
print("Dataset Shape:", df.shape)
# Completeness Score
print("\n===== COMPLETENESS SCORE =====")

total_values = df.size
missing_values = df.isnull().sum().sum()
complete_values = total_values - missing_values

completeness_score = (complete_values / total_values) * 100

print("Total Values:", total_values)
print("Missing Values:", missing_values)
print("Complete Values:", complete_values)
print("Completeness Score:", round(completeness_score, 2), "%")
# Column-wise Completeness Score
print("\n===== COLUMN-WISE COMPLETENESS =====")

for column in df.columns:
    score = df[column].notnull().mean() * 100

    print(column, ":", round(score, 2), "%")
    # Validity Checks
print("\n===== VALIDITY CHECKS =====")

print("Invalid Quantity:",
      pd.to_numeric(df['Quantity'], errors='coerce').isnull().sum())

print("Invalid UnitPrice:",
      pd.to_numeric(df['UnitPrice'], errors='coerce').isnull().sum())

print("Invalid InvoiceDate:",
      pd.to_datetime(df['InvoiceDate'], errors='coerce').isnull().sum())

print("Negative UnitPrice:",
      (df['UnitPrice'] < 0).sum())
# Consistency Checks
print("\n===== CONSISTENCY CHECKS =====")

print("Duplicate Rows:", df.duplicated().sum())

print("Missing Descriptions:",
      df['Description'].isnull().sum())

print("Negative Quantities:",
      (df['Quantity'] < 0).sum())

print("Missing Customer IDs:",
      df['CustomerID'].isnull().sum())
# Overall Data Quality Score
print("\n===== OVERALL DATA QUALITY SCORE =====")

completeness = df.notnull().values.mean() * 100

valid_quantity = pd.to_numeric(
    df['Quantity'], errors='coerce'
).notnull().mean() * 100

valid_price = pd.to_numeric(
    df['UnitPrice'], errors='coerce'
).notnull().mean() * 100

valid_date = pd.to_datetime(
    df['InvoiceDate'], errors='coerce'
).notnull().mean() * 100

validity = (
    valid_quantity + valid_price + valid_date
) / 3

consistency = (
    1 - df.duplicated().mean()
) * 100

overall_score = (
    completeness + validity + consistency
) / 3

print("Completeness Score:", round(completeness, 2), "%")
print("Validity Score:", round(validity, 2), "%")
print("Consistency Score:", round(consistency, 2), "%")
print("Overall Data Quality Score:", round(overall_score, 2), "%")