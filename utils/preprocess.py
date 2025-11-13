import pandas as pd

def prepare_time_series(df):
    """
    Prepares dataframe for Prophet forecasting.
    Scales price to prevent overflow issues.
    """
    df = df.copy()
    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
    df["timestamp"] = df["timestamp"].dt.tz_localize(None)
    df["price_usd"] = pd.to_numeric(df["price_usd"], errors="coerce")
    df = df.dropna(subset=["price_usd"])
    if df.empty:
        return pd.DataFrame(columns=["ds", "y"])
    # Scale to avoid Prophet overflow
    df["price_usd"] = df["price_usd"] / 1e3
    ts = df.rename(columns={"timestamp": "ds", "price_usd": "y"})[["ds", "y"]]
    return ts

def prepare_time_series_arima(df):
    """
    Prepares dataframe for ARIMA forecasting.
    Uses original USD prices (unscaled) for better ARIMA performance.
    """
    df = df.copy()
    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True).dt.tz_localize(None)
    df["price_usd"] = pd.to_numeric(df["price_usd"], errors="coerce")
    df = df.dropna(subset=["price_usd"])
    ts = df.rename(columns={"timestamp": "ds", "price_usd": "y"})[["ds", "y"]]
    return ts
