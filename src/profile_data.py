import pandas as pd

# Load cleaned dataset
file_path = "data/processed/online_retail_cleaned.csv"

df = pd.read_csv(file_path)

print("DATASET LOADED SUCCESSFULLY!")
print("Dataset Shape:", df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())
# Statistical Profiling
print("\n===== STATISTICAL PROFILE =====")

print(df.describe())
# Column-wise Quality Analysis
print("\n===== COLUMN-WISE QUALITY ANALYSIS =====")

quality_report = pd.DataFrame({
    "Data Type": df.dtypes,
    "Missing Values": df.isnull().sum(),
    "Missing Percentage": (df.isnull().mean() * 100).round(2)
})

print(quality_report)
# Unique Value Analysis
print("\n===== UNIQUE VALUE ANALYSIS =====")

for column in df.columns:
    print(column, ":", df[column].nunique(), "unique values")
    # Generate Data Quality Report
quality_report = pd.DataFrame({
    "Column": df.columns,
    "Data Type": df.dtypes.astype(str).values,
    "Missing Values": df.isnull().sum().values,
    "Missing Percentage": (
        df.isnull().mean() * 100
    ).round(2).values,
    "Unique Values": df.nunique().values
})

quality_report.to_csv(
    "reports/data_quality_report.csv",
    index=False
)

print("\nDATA QUALITY REPORT GENERATED SUCCESSFULLY!")
print("Saved Location: reports/data_quality_report.csv")
