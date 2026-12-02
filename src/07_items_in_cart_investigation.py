
import pandas as pd

df = pd.read_csv("data/processed/cleaned_dataset.csv")

print("\n===== ITEMS IN CART INVESTIGATION =====")

data = df["ItemsInCart"].dropna()

print("\nBasic Statistics:")
print(data.describe())

print("\nValues greater than 14:")
print("Count:", (data > 14).sum())

print("\nTop 20 Highest Values:")
print(
    df.nlargest(20, "ItemsInCart")[
        ["OrderID", "ItemsInCart", "Quantity", "UnitPrice", "TotalPrice"]
    ].to_string(index=False)
)

print("\nCorrelation with TotalPrice:")
print("Pearson:", df["ItemsInCart"].corr(df["TotalPrice"]))
print("Spearman:", df["ItemsInCart"].corr(df["TotalPrice"], method="spearman"))

print("\n===== INVESTIGATION COMPLETED =====")
