
import pandas as pd
import matplotlib.pyplot as plt

# Load top 10 country sales data
df = pd.read_csv("reports/top_10_countries.csv")

# Sort revenue in descending order
df = df.sort_values(by="Revenue", ascending=False)

# Create bar chart
plt.figure(figsize=(12, 6))

plt.bar(
    df["Country"],
    df["Revenue"],
    color="skyblue"
)

plt.title("Top 10 Countries by Sales Revenue")
plt.xlabel("Country")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()

# Save chart
plt.savefig("reports/top_10_countries_chart.png")

plt.show()

print("Country sales visualization created successfully!")
