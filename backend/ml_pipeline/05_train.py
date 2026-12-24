import pandas as pd
import joblib
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "dataset" / "cleaned_icecream.csv"
MODEL_DIR = BASE_DIR / "model"
MODEL_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_PATH)

X = df[["Temperature"]]
y = df["Revenue"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

MODEL_PATH = MODEL_DIR / "icecream_model.pkl"
joblib.dump(model, MODEL_PATH)

print("Model Training Completed!")
print("Slope:", model.coef_[0])
print("Intercept:", model.intercept_)
print("Model Saved:", MODEL_PATH)