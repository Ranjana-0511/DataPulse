import pandas as pd

# Load cleaned dataset
file_path = "data/processed/online_retail_cleaned.csv"

df = pd.read_csv(file_path)

print("DATASET LOADED SUCCESSFULLY!")
print("Dataset Shape:", df.shape)
# Quantity Business Rule Validation
print("\n===== QUANTITY VALIDATION =====")

zero_quantity = (df['Quantity'] == 0).sum()
negative_quantity = (df['Quantity'] < 0).sum()
positive_quantity = (df['Quantity'] > 0).sum()

print("Zero Quantity:", zero_quantity)
print("Negative Quantity:", negative_quantity)
print("Positive Quantity:", positive_quantity)

if zero_quantity == 0:
    print("Quantity Validation: PASSED")
else:
    print("Quantity Validation: FAILED")
    # Unit Price Business Rule Validation
print("\n===== UNIT PRICE VALIDATION =====")

negative_price = (df['UnitPrice'] < 0).sum()
zero_price = (df['UnitPrice'] == 0).sum()
positive_price = (df['UnitPrice'] > 0).sum()

print("Negative Prices:", negative_price)
print("Zero Prices:", zero_price)
print("Positive Prices:", positive_price)

if negative_price == 0:
    print("Unit Price Validation: PASSED")
else:
    print("Unit Price Validation: FAILED")
    # Invoice Number Validation
print("\n===== INVOICE NUMBER VALIDATION =====")

missing_invoice = df['InvoiceNo'].isnull().sum()

empty_invoice = (
    df['InvoiceNo'].astype(str).str.strip() == ""
).sum()

print("Missing Invoice Numbers:", missing_invoice)
print("Empty Invoice Numbers:", empty_invoice)

if missing_invoice == 0 and empty_invoice == 0:
    print("Invoice Validation: PASSED")
else:
    print("Invoice Validation: FAILED")
    # Generate Business Validation Report
print("\n===== BUSINESS VALIDATION REPORT =====")

validation_report = pd.DataFrame({
    "Validation Rule": [
        "Zero Quantity",
        "Negative UnitPrice",
        "Missing Invoice Number",
        "Empty Invoice Number"
    ],
    "Failed Records": [
        (df['Quantity'] == 0).sum(),
        (df['UnitPrice'] < 0).sum(),
        df['InvoiceNo'].isnull().sum(),
        (df['InvoiceNo'].astype(str).str.strip() == "").sum()
    ]
})

validation_report["Status"] = validation_report[
    "Failed Records"
].apply(lambda x: "PASSED" if x == 0 else "FAILED")

print(validation_report)

validation_report.to_csv(
    "reports/business_validation_report.csv",
    index=False
)

print("\nBUSINESS VALIDATION REPORT SAVED SUCCESSFULLY!")