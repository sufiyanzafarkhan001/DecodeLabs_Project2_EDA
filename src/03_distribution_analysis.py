
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/processed/cleaned_dataset.csv")

columns = ["Quantity", "UnitPrice", "ItemsInCart", "TotalPrice"]

print("\n========== DISTRIBUTION ANALYSIS ==========")

for column in columns:
    print(f"\n{column} Distribution:")
    print("Skewness:", df[column].skew())
    print("Mean:", df[column].mean())
    print("Median:", df[column].median())

    plt.figure(figsize=(8, 5))
    sns.histplot(df[column].dropna(), kde=True)
    plt.title(f"Distribution of {column}")
    plt.xlabel(column)
    plt.ylabel("Frequency")
    plt.tight_layout()

    plt.savefig(f"visualizations/{column}_distribution.png")
    plt.show()

print("\n========== ANALYSIS COMPLETED ==========")
