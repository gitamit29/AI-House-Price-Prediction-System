import joblib
import pandas as pd

# Load model
data = joblib.load("model/house_model.pkl")

model = data["model"]
features = data["features"]
rmse = data["rmse"]

MODEL_VERSION = "1.0.0"


def predict_output(user_input: dict):

    df = pd.DataFrame([user_input])

    # Feature Engineering
    df["rooms_per_household"] = df["Area_Sq"] / df["floors"]
    df["bedrooms_per_room"] = df["Bedrooms"] / df["Area_Sq"]
    df["population_per_household"] = df["Bathrooms"] / df["floors"]

    # Arrange columns exactly as used during training
    df = df[features]

    prediction = model.predict(df)[0]

    if prediction < 800000:
        category = "Budget House"
    elif prediction < 1200000:
        category = "Medium Price"
    elif prediction < 1800000:
        category = "Premium"
    else:
        category = "Luxury"

    return {
        "predicted_price": round(float(prediction), 2),
        "price_range": {
            "min": round(float(prediction - rmse), 2),
            "max": round(float(prediction + rmse), 2),
        },
        "category": category,
    }