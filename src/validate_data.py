import pandas as pd

# Load cleaned dataset
file_path = "data/processed/online_retail_cleaned.csv"

df = pd.read_csv(file_path)

print("Cleaned Dataset Loaded Successfully!")
print("Dataset Shape:", df.shape)
# Check column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nTOTAL COLUMNS:", len(df.columns))
# Check data types
print("\nDATA TYPES:")
print(df.dtypes)

print("\nDATA TYPE VALIDATION:")
print("InvoiceDate:", df['InvoiceDate'].dtype)
print("Quantity:", df['Quantity'].dtype)
print("UnitPrice:", df['UnitPrice'].dtype)
print("CustomerID:", df['CustomerID'].dtype)
# Convert InvoiceDate to datetime
df['InvoiceDate'] = pd.to_datetime(
    df['InvoiceDate'],
    errors='coerce'
)

print("\nAFTER DATE CONVERSION:")
print("InvoiceDate:", df['InvoiceDate'].dtype)
print("Invalid Dates:", df['InvoiceDate'].isnull().sum())
# Check missing values
print("\nMISSING VALUES VALIDATION:")
print(df.isnull().sum())

print("\nTOTAL MISSING VALUES:",
      df.isnull().sum().sum())
# Check duplicate records
print("\nDUPLICATE VALIDATION:")

duplicate_count = df.duplicated().sum()

print("Duplicate Rows:", duplicate_count)

if duplicate_count == 0:
    print("Duplicate Validation: PASSED")
else:
    print("Duplicate Validation: FAILED")
    # Numeric value validation
print("\nNUMERIC VALUE VALIDATION:")

print("Quantity missing:",
      df['Quantity'].isnull().sum())

print("UnitPrice missing:",
      df['UnitPrice'].isnull().sum())

print("Negative Quantity:",
      (df['Quantity'] < 0).sum())

print("Negative UnitPrice:",
      (df['UnitPrice'] < 0).sum())
# Final validation summary
print("\n===== FINAL VALIDATION SUMMARY =====")

print("Total Rows:", len(df))
print("Total Columns:", len(df.columns))
print("Total Missing Values:", df.isnull().sum().sum())
print("Total Duplicate Rows:", df.duplicated().sum())
print("Invalid Dates:", df['InvoiceDate'].isnull().sum())

print("\nDATASET VALIDATION COMPLETED!")
