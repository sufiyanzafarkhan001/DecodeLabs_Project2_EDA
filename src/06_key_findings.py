
import pandas as pd

df = pd.read_csv("data/processed/cleaned_dataset.csv")

columns = ["Quantity", "UnitPrice", "ItemsInCart", "TotalPrice"]

print("\n========== KEY FINDINGS ==========")

# Spearman correlation
print("\n--- Spearman Correlation ---")
spearman = df[columns].corr(method="spearman")
print(spearman)
spearman.to_csv("reports/spearman_correlation.csv")

# Unusual ItemsInCart values
print("\n--- ItemsInCart Investigation ---")
print("Minimum:", df["ItemsInCart"].min())
print("Maximum:", df["ItemsInCart"].max())
print("Median:", df["ItemsInCart"].median())
print("\n10 Highest ItemsInCart Values:")
print(df.nlargest(10, "ItemsInCart")[
    ["OrderID", "ItemsInCart", "Quantity", "TotalPrice"]
])

# Missing values
print("\n--- Missing Values ---")
print(df.isnull().sum())

# Categorical summaries
print("\n--- Payment Method ---")
print(df["PaymentMethod"].value_counts())

print("\n--- Order Status ---")
print(df["OrderStatus"].value_counts())

# Save summary
with open("reports/eda_summary.txt", "w") as file:
    file.write("EXPLORATORY DATA ANALYSIS - KEY FINDINGS\n\n")
    file.write(f"Dataset Shape: {df.shape}\n\n")
    file.write("Missing Values:\n")
    file.write(df.isnull().sum().to_string())
    file.write("\n\nSpearman Correlation:\n")
    file.write(spearman.to_string())
    file.write("\n\nPayment Method Counts:\n")
    file.write(df["PaymentMethod"].value_counts().to_string())
    file.write("\n\nOrder Status Counts:\n")
    file.write(df["OrderStatus"].value_counts().to_string())

print("\nEDA SUMMARY SAVED SUCCESSFULLY!")
print("\n========== ANALYSIS COMPLETED ==========")
