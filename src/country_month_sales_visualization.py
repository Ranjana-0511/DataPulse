
import pandas as pd
import matplotlib.pyplot as plt

# Load top 10 country monthly sales
df = pd.read_csv("reports/top_10_country_month_sales.csv")

# Create pivot table
pivot_df = df.pivot(
    index="Month",
    columns="Country",
    values="Revenue"
).fillna(0)

# Plot monthly sales trends
plt.figure(figsize=(14, 7))

for country in pivot_df.columns:
    plt.plot(
        pivot_df.index,
        pivot_df[country],
        marker="o",
        label=country
    )

plt.title("Monthly Sales Trends - Top 10 Countries")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(range(1, 13))
plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
plt.grid(True, linestyle="--", alpha=0.5)

plt.tight_layout()

# Save chart
plt.savefig("reports/country_month_sales_chart.png")

plt.show()

print("Country monthly sales visualization created successfully!")
