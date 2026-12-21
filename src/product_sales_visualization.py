
import pandas as pd
import matplotlib.pyplot as plt

# Load top 10 products
df = pd.read_csv("reports/top_10_products.csv")

# Sort by revenue
df = df.sort_values(by="Revenue", ascending=True)

# Create horizontal bar chart
plt.figure(figsize=(12, 7))

plt.barh(
    df["Description"],
    df["Revenue"],
    color="skyblue"
)

plt.title("Top 10 Products by Sales Revenue")
plt.xlabel("Total Revenue")
plt.ylabel("Product Name")

plt.tight_layout()

# Save chart
plt.savefig("reports/top_10_products_chart.png")

plt.show()

print("Product sales visualization created successfully!")
