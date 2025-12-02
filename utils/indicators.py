import pandas as pd

def calculate_sma(df, period=14):
    """Calculate Simple Moving Average."""
    return df['price_usd'].rolling(window=period).mean()

def calculate_ema(df, period=14):
    """Calculate Exponential Moving Average."""
    return df['price_usd'].ewm(span=period, adjust=False).mean()

def calculate_rsi(df, period=14):
    """Calculate Relative Strength Index."""
    delta = df['price_usd'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    return rsi
