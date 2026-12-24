
import pandas as pd
import joblib
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.model_selection import train_test_split

# Project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Load cleaned dataset
df = pd.read_csv(
    BASE_DIR / "dataset" / "cleaned_icecream.csv"
)

# Separate input and target
X = df[["Temperature"]]
y = df["Revenue"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Load trained model
model = joblib.load(
    BASE_DIR / "model" / "icecream_model.pkl"
)

# Predict test data
y_pred = model.predict(X_test)

# Create visualization folder
OUTPUT_DIR = BASE_DIR / "visualizations"
OUTPUT_DIR.mkdir(exist_ok=True)

# Graph 1: Temperature vs Revenue
plt.figure(figsize=(9, 6))

plt.scatter(X["Temperature"], y, label="Actual Revenue")

plt.xlabel("Temperature")
plt.ylabel("Revenue")
plt.title("Temperature vs Revenue")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "01_temperature_vs_revenue.png")
plt.show()


# Graph 2: Actual vs Predicted Revenue
plt.figure(figsize=(9, 6))

plt.scatter(
    X_test["Temperature"],
    y_test,
    label="Actual Revenue"
)

plt.scatter(
    X_test["Temperature"],
    y_pred,
    label="Predicted Revenue",
    marker="x"
)

plt.xlabel("Temperature")
plt.ylabel("Revenue")
plt.title("Actual vs Predicted Revenue")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "02_actual_vs_predicted.png")
plt.show()


# Graph 3: Linear Regression Best Fit Line
sorted_data = X.sort_values(by="Temperature")
line_predictions = model.predict(sorted_data)

plt.figure(figsize=(9, 6))

plt.scatter(X["Temperature"], y, label="Actual Data")

plt.plot(
    sorted_data["Temperature"],
    line_predictions,
    label="Best Fit Regression Line"
)

plt.xlabel("Temperature")
plt.ylabel("Revenue")
plt.title("Linear Regression Best Fit Line")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "03_best_fit_line.png")
plt.show()


print("All Visualizations Generated Successfully!")
print("Saved Location:", OUTPUT_DIR)
