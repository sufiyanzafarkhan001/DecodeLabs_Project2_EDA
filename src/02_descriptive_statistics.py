
import pandas as pd

df = pd.read_csv("data/processed/cleaned_dataset.csv")

# Select numerical columns
numeric_columns = [
    "Quantity",
    "UnitPrice",
    "ItemsInCart",
    "TotalPrice"
]

# Calculate descriptive statistics
stats = df[numeric_columns].describe().T

# Add mean, median and count separately
stats["median"] = df[numeric_columns].median()
stats["missing_values"] = df[numeric_columns].isnull().sum()

print("\n========== DESCRIPTIVE STATISTICS ==========")
print(stats)

# Save statistics report
stats.to_csv("reports/descriptive_statistics.csv")

# Analyze categorical columns
print("\n========== PAYMENT METHOD COUNTS ==========")
print(df["PaymentMethod"].value_counts())

print("\n========== ORDER STATUS COUNTS ==========")
print(df["OrderStatus"].value_counts())

print("\n========== ANALYSIS COMPLETED ==========")
