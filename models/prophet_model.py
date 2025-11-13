# models/prophet_model.py
import pandas as pd
from prophet import Prophet
from sklearn.metrics import mean_squared_error, mean_absolute_error
import numpy as np

def predict_prophet(ts, periods=7, print_summary=True):
  
    df = ts.copy()
    df["ds"] = pd.to_datetime(df["ds"]).dt.tz_localize(None)
    df["y"] = pd.to_numeric(df["y"], errors="coerce")
    df = df.dropna(subset=["y"])

    if df.empty or df["y"].nunique() < 2:
        print("[Prophet] Not enough data to fit model.")
        return None

    # --- Train/Test Split for Accuracy ---
    test_size = min(periods, max(1, len(df)//5))  # 20% for testing or at least 1
    train = df[:-test_size]
    test = df[-test_size:]

    # --- Fit Prophet Model ---
    model = Prophet(daily_seasonality=True)
    model.fit(train)

    # --- Make Forecast ---
    future = model.make_future_dataframe(periods=periods)
    forecast = model.predict(future)
    forecast["ds"] = pd.to_datetime(forecast["ds"]).dt.tz_localize(None)

    # --- Accuracy Metrics ---
    if len(test) > 0:
        y_true = test["y"].values
        y_pred = forecast["yhat"].values[-len(test):]
        mae = mean_absolute_error(y_true, y_pred)
        rmse = np.sqrt(mean_squared_error(y_true, y_pred))

        if print_summary:
            print("\n[Prophet Model Accuracy]")
            print(f"MAE: {mae:.4f}, RMSE: {rmse:.4f}")

    # --- Model Parameters Summary ---
    if print_summary:
        print("\n[Prophet Model Parameters]")
        for param, value in model.params.items():
            print(f"{param}: {value.shape if hasattr(value,'shape') else value}")

    return forecast
