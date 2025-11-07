import pandas as pd
from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
import joblib

print("Starting model training...")

# Paths
data_path = Path("C:/BATCH16-1/ai-crop-price-prediction/ai_ready_data")
model_path = Path("C:/BATCH16-1/ai-crop-price-prediction/models")
model_path.mkdir(exist_ok=True)

# Load train/test data
X_train = pd.read_csv(data_path / "X_train.csv")
X_test = pd.read_csv(data_path / "X_test.csv")
y_train = pd.read_csv(data_path / "y_train.csv").values.ravel()
y_test = pd.read_csv(data_path / "y_test.csv").values.ravel()

print(f"Training on {len(X_train)} rows, testing on {len(X_test)} rows.")

# Initialize model
rf = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)

# Train model
rf.fit(X_train, y_train)
print("Model training completed.")

# Evaluate
y_pred = rf.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
print(f"Test MSE: {mse:.2f}")

# Save the trained model
joblib.dump(rf, model_path / "rf_crop_price_model.pkl")
print(f"Model saved to {model_path / 'rf_crop_price_model.pkl'}")
