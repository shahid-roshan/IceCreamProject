import pandas as pd
import joblib
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "dataset" / "cleaned_icecream.csv"
MODEL_PATH = BASE_DIR / "model" / "icecream_model.pkl"

df = pd.read_csv(DATA_PATH)

X = df[["Temperature"]]
y = df["Revenue"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = joblib.load(MODEL_PATH)

train_predictions = model.predict(X_train)
test_predictions = model.predict(X_test)

train_score = r2_score(y_train, train_predictions)
test_score = r2_score(y_test, test_predictions)

print("MODEL FITTING ANALYSIS")

print("Training R2 Score:", train_score)
print("Testing R2 Score:", test_score)

if train_score < 0.7 and test_score < 0.7:
    print("Model may be Underfitting")

elif train_score > 0.9 and test_score < train_score - 0.1:
    print("Model may be Overfitting")

else:
    print("Model shows good fitting")