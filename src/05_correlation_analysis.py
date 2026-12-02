
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/processed/cleaned_dataset.csv")

columns = ["Quantity", "UnitPrice", "ItemsInCart", "TotalPrice"]

correlation = df[columns].corr()

print("\n========== CORRELATION MATRIX ==========")
print(correlation)

# Save correlation matrix
correlation.to_csv("reports/correlation_matrix.csv")

# Create heatmap
plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Correlation Heatmap")
plt.tight_layout()

plt.savefig("visualizations/correlation_heatmap.png")
plt.show()

print("\n========== CORRELATION ANALYSIS COMPLETED ==========")
