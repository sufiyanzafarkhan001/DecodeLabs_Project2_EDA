
import pandas as pd

df = pd.read_csv("data/processed/cleaned_dataset.csv")

columns = ["Quantity", "UnitPrice", "ItemsInCart", "TotalPrice"]

print("\n========== OUTLIER DETECTION (IQR) ==========")

for column in columns:
    data = df[column].dropna()

    Q1 = data.quantile(0.25)
    Q3 = data.quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = data[(data < lower_limit) | (data > upper_limit)]

    print(f"\nColumn: {column}")
    print("Q1:", Q1)
    print("Q3:", Q3)
    print("IQR:", IQR)
    print("Lower Limit:", lower_limit)
    print("Upper Limit:", upper_limit)
    print("Outlier Count:", len(outliers))

    print("Outlier Values:")
    print(outliers.tolist())

print("\n========== ANALYSIS COMPLETED ==========")
