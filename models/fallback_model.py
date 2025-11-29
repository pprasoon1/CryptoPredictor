import numpy as np
import pandas as pd
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler

def predict_mlp(df, prediction_days=60, forecast_days=30):
    """
    Lightweight Neural Network (MLP) prediction as a stable alternative to LSTM.
    """
    if df.empty or len(df) < prediction_days:
        return None

    df = df.copy()
    df['timestamp'] = pd.to_datetime(df['timestamp'], utc=True)
    df.set_index('timestamp', inplace=True)
    price = df['price_usd'].ffill()
    
    # Create sequences for training
    data = price.values
    X, y = [], []
    for i in range(prediction_days, len(data)):
        X.append(data[i-prediction_days:i])
        y.append(data[i])
        
    X, y = np.array(X), np.array(y)
    
    # Scaling
    scaler_X = StandardScaler()
    scaler_y = StandardScaler()
    X_scaled = scaler_X.fit_transform(X)
    y_scaled = scaler_y.fit_transform(y.reshape(-1, 1)).flatten()
    
    # Simple MLP Regressor (Neural Network)
    model = MLPRegressor(hidden_layer_sizes=(50, 50), activation='relu', solver='adam', max_iter=500)
    model.fit(X_scaled, y_scaled)
    
    # Forecast
    last_sequence = data[-prediction_days:].reshape(1, -1)
    predictions = []
    
    current_seq = last_sequence
    for _ in range(forecast_days):
        current_seq_scaled = scaler_X.transform(current_seq)
        pred_scaled = model.predict(current_seq_scaled)
        pred = scaler_y.inverse_transform(pred_scaled.reshape(-1, 1))[0, 0]
        predictions.append(pred)
        
        # Update sequence
        current_seq = np.append(current_seq[:, 1:], [[pred]], axis=1)
        
    forecast_index = pd.date_range(start=price.index[-1] + pd.Timedelta(days=1), periods=forecast_days, freq='D')
    forecast_df = pd.DataFrame({"ds": forecast_index, "yhat": predictions})
    return forecast_df
