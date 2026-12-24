import pandas as pd
from pathlib import Path
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import cross_val_score

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "dataset" / "cleaned_icecream.csv"

df = pd.read_csv(DATA_PATH)

X = df[["Temperature"]]
y = df["Revenue"]

model = LinearRegression()

scores = cross_val_score(
    model,
    X,
    y,
    cv=5,
    scoring="r2"
)

print("GENERALIZATION CHECK")
print("Cross Validation Scores:", scores)
print("Average R2 Score:", scores.mean())