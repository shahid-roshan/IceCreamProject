import pandas as pd
from pathlib import Path

# Dataset path
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "dataset" / "Ice Cream.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)

print("DATASET OVERVIEW")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nStatistical Summary:")
print(df.describe())

print("\nCorrelation:")
print(df.corr())