
import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("reports/week_of_month_sales.csv")

# Create labels
df["Week_Name"] = df["Week_of_Month"].apply(
    lambda week: f"Week {int(week)}"
)

# Create bar chart
plt.figure(figsize=(10, 6))

plt.bar(
    df["Week_Name"],
    df["Revenue"],
    color="skyblue",
    edgecolor="black"
)

plt.title("Sales Revenue by Week of Month")
plt.xlabel("Week of Month")
plt.ylabel("Total Revenue")
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

# Save chart
plt.savefig("reports/week_of_month_chart.png")

plt.show()

print("Week of month visualization created successfully!")
