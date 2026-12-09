import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Research Questions
# 1. How are restaurant bills distributed?
# 2. How do tips vary across different days?
# 3. Are larger bills associated with larger tips?
# 4. Which numerical variables are strongly correlated?

# Load dataset
df = sns.load_dataset("tips")

print("\n--- DATASET PREVIEW ---")
print(df.head())

print("\n--- DATASET SHAPE ---")
print(df.shape)

print("\n--- DATASET INFORMATION ---")
df.info()

print("\n--- DESCRIPTIVE STATISTICS ---")
print(df.describe())

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- CORRELATION MATRIX ---")
print(df.select_dtypes("number").corr())
os.makedirs("charts", exist_ok=True)

sns.set_theme(style="whitegrid", palette="colorblind")
plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x="total_bill",
    bins=20,
    kde=True,
    color="#0072B2"
)

plt.title("Distribution of Restaurant Bills")
plt.xlabel("Total Bill (USD)")
plt.ylabel("Number of Meals")

plt.tight_layout()
plt.savefig("charts/histogram.png", dpi=150)
plt.close()
plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="day",
    y="tip",
    hue="day",
    palette="colorblind",
    legend=False
)

plt.title("Distribution of Tips by Day")
plt.xlabel("Day")
plt.ylabel("Tip Amount (USD)")

plt.tight_layout()
plt.savefig("charts/boxplot.png", dpi=150)
plt.close()
plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="total_bill",
    y="tip",
    hue="time",
    palette="colorblind",
    alpha=0.8
)

plt.title("Larger Bills Tend to Have Larger Tips")
plt.xlabel("Total Bill (USD)")
plt.ylabel("Tip Amount (USD)")

plt.tight_layout()
plt.savefig("charts/scatterplot.png", dpi=150)
plt.close()
plt.figure(figsize=(7, 5))

correlation = df.select_dtypes("number").corr()

sns.heatmap(
    correlation,
    annot=True,
    fmt=".2f",
    cmap="Blues",
    vmin=-1,
    vmax=1,
    linewidths=0.5
)

plt.title("Correlation Between Numerical Variables")

plt.tight_layout()
plt.savefig("charts/heatmap.png", dpi=150)
plt.close()
plt.figure(figsize=(8, 5))

average_tips = df.groupby(
    "day", observed=True
)["tip"].mean()

average_tips.plot(
    kind="bar",
    color="#0072B2",
    rot=0
)

plt.title("Average Tip Amount by Day")
plt.xlabel("Day")
plt.ylabel("Average Tip (USD)")
plt.ylim(bottom=0)

plt.tight_layout()
plt.savefig("charts/bar_chart.png", dpi=150)
plt.close()

print("\n--- AVERAGE TIP BY DAY ---")
print(average_tips.round(2))

print("\nAll five charts generated successfully!")
# PHASE 3 - COMBINED DASHBOARD

fig, axes = plt.subplots(2, 2, figsize=(14, 11))

fig.suptitle(
    "Restaurant Tips - Data Visualization",
    fontsize=20,
    fontweight="bold"
)

median_tips = df.groupby("day", observed=True)["tip"].median()

# 1. Histogram
sns.histplot(
    data=df,
    x="total_bill",
    bins=20,
    color="#0072B2",
    ax=axes[0, 0]
)

axes[0, 0].set(
    title="Middle 50% of bills range from $13.35 to $24.13",
    xlabel="Total Bill (USD)",
    ylabel="Number of Meals"
)

# 2. Box plot
sns.boxplot(
    data=df,
    x="day",
    y="tip",
    hue="day",
    palette="colorblind",
    legend=False,
    ax=axes[0, 1]
)

axes[0, 1].set(
    title=f"{median_tips.idxmax()} has the highest median tip",
    xlabel="Day",
    ylabel="Tip Amount (USD)"
)

# 3. Scatter plot
sns.scatterplot(
    data=df,
    x="total_bill",
    y="tip",
    hue="time",
    palette="colorblind",
    alpha=0.8,
    ax=axes[1, 0]
)

axes[1, 0].set(
    title="Larger bills tend to have larger tips",
    xlabel="Total Bill (USD)",
    ylabel="Tip Amount (USD)"
)

# 4. Correlation heatmap
sns.heatmap(
    correlation,
    annot=True,
    fmt=".2f",
    cmap="Blues",
    vmin=-1,
    vmax=1,
    linewidths=0.5,
    ax=axes[1, 1]
)

axes[1, 1].set_title("Bill and tip have the strongest correlation")

# Takeaways below each chart
takeaways = [
    "The middle half of bills falls between $13.35 and $24.13.",
    f"{median_tips.idxmax()} has a median tip of ${median_tips.max():.2f}.",
    "Bill amount and tip show a positive association.",
    "Bill and tip have a correlation of 0.68."
]

for ax, takeaway in zip(axes.flat, takeaways):
    ax.text(
        0.5, -0.22,
        takeaway,
        transform=ax.transAxes,
        ha="center",
        fontsize=10
    )

plt.tight_layout(rect=[0, 0, 1, 0.95], h_pad=4)

plt.savefig(
    "charts/tips_dashboard.png",
    dpi=150,
    bbox_inches="tight"
)

plt.close()

print("\n--- MEDIAN TIP BY DAY ---")
print(median_tips.round(2))

print("\nDashboard generated successfully!")