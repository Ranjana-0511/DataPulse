import pandas as pd

# Load dataset
file_path = "data/raw/Online Retail.xlsx"
df = pd.read_excel(file_path)

# Dataset overview
print("\nDATASET SHAPE:")
print(df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nDATA TYPES:")
print(df.dtypes)

# Missing value count
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Missing value percentage
print("\nMISSING VALUE PERCENTAGE:")
print((df.isnull().mean() * 100).round(2))
