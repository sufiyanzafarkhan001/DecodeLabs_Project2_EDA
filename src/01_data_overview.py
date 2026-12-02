
import pandas as pd

# Load the cleaned dataset
df = pd.read_csv("data/processed/cleaned_dataset.csv")

print("\n========== DATASET OVERVIEW ==========")

# Dataset dimensions
print("\nDataset Shape:", df.shape)

# Column names
print("\nColumn Names:")
print(df.columns.tolist())

# First five records
print("\nFirst Five Records:")
print(df.head())

# Dataset information
print("\nDataset Information:")
df.info()

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate records
print("\nDuplicate Records:", df.duplicated().sum())

print("\n========== OVERVIEW COMPLETED ==========")
