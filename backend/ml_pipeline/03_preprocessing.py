import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "dataset" / "Ice Cream.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)

# Remove duplicate rows
df = df.drop_duplicates()

# Check missing values
print("Missing Values:")
print(df.isnull().sum())

# Remove rows with missing values
df = df.dropna()

# Save cleaned dataset
OUTPUT_PATH = BASE_DIR / "dataset" / "cleaned_icecream.csv"
df.to_csv(OUTPUT_PATH, index=False)

print("\nPreprocessing Complete")
print("Cleaned Dataset Shape:", df.shape)
print("Cleaned Dataset Saved:", OUTPUT_PATH)