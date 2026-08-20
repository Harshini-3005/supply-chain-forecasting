import joblib
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error
from xgboost import XGBRegressor
from src.config import MODEL_PATH

FEATURES = [
    "month", "dayofweek", "day", "weekofyear",
    "lag_1", "lag_7", "rolling_mean_7",
    "Inventory_Level", "Supplier_Lead_Time", "Promotions", "Unit_Price"
]

def train_demand_model(df):
    data = df.dropna(subset=FEATURES + ["Units_Sold"]).copy()
    if len(data) < 30:
        raise ValueError("Not enough valid rows to train the model.")
    X = data[FEATURES]
    y = data["Units_Sold"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, shuffle=False, random_state=42
    )
    model = XGBRegressor(
        n_estimators=250, max_depth=6, learning_rate=0.05,
        subsample=0.9, colsample_bytree=0.9,
        objective="reg:squarederror", random_state=42
    )
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    metrics = {
        "MAE": float(mean_absolute_error(y_test, predictions)),
        "RMSE": float(mean_squared_error(y_test, predictions) ** 0.5),
        "Training Rows": int(len(X_train)),
        "Test Rows": int(len(X_test))
    }
    joblib.dump({"model": model, "features": FEATURES, "metrics": metrics}, MODEL_PATH)
    return model, metrics, data

def load_model():
    return joblib.load(MODEL_PATH)
