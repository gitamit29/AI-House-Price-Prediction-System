import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_squared_error,
    mean_absolute_error,
    r2_score,
)

# -----------------------------
# Load Dataset
# -----------------------------
DATA_PATH = "dataset/house_data.csv"

if not os.path.exists(DATA_PATH):
    raise FileNotFoundError(f"{DATA_PATH} not found.")

df = pd.read_csv(DATA_PATH)

print("Dataset Loaded Successfully")
print(df.head())

# -----------------------------
# Feature Engineering
# -----------------------------
df["rooms_per_household"] = df["Area_Sq"] / df["floors"]
df["bedrooms_per_room"] = df["Bedrooms"] / df["Area_Sq"]
df["population_per_household"] = df["Bathrooms"] / df["floors"]

# -----------------------------
# Features & Target
# -----------------------------
features = [
    "Area_Sq",
    "Income",
    "Bedrooms",
    "Bathrooms",
    "floors",
    "House_age",
    "location_score",
    "Parking",
    "rooms_per_household",
    "bedrooms_per_room",
    "population_per_household",
]

target = "Price"

X = df[features]
y = df[target]

# -----------------------------
# Train Test Split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
)

# -----------------------------
# Train Model
# -----------------------------
model = RandomForestRegressor(
    n_estimators=300,
    random_state=42,
    n_jobs=-1,
)

print("\nTraining model...")
model.fit(X_train, y_train)

# -----------------------------
# Prediction
# -----------------------------
pred = model.predict(X_test)

# -----------------------------
# Evaluation
# -----------------------------
rmse = mean_squared_error(y_test, pred) ** 0.5
mae = mean_absolute_error(y_test, pred)
r2 = r2_score(y_test, pred)

print("\nModel Performance")
print("-" * 30)
print(f"RMSE : {rmse:.2f}")
print(f"MAE  : {mae:.2f}")
print(f"R²   : {r2:.4f}")

# -----------------------------
# Save Model
# -----------------------------
os.makedirs("model", exist_ok=True)

joblib.dump(
    {
        "model": model,
        "features": features,
        "rmse": rmse,
    },
    "model/house_model.pkl",
)

print("\nModel saved successfully!")
print("Location: model/house_model.pkl")