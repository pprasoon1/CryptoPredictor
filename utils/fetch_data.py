# utils/fetch_data.py
import requests
import pandas as pd
import time
from datetime import datetime
from utils.config import API_BASE, COINS
import streamlit as st

def safe_get(url, params=None, retries=3, delay=2):
    """Retry GET request on 429 error."""
    for i in range(retries):
        try:
            r = requests.get(url, params=params, timeout=10)
            r.raise_for_status()
            return r.json()
        except requests.exceptions.HTTPError as e:
            if r.status_code == 429:
                time.sleep(delay * (i + 1))
            else:
                raise
    return {}

@st.cache_data(ttl=300)
def fetch_current_prices():
    """Fetch current prices for all coins."""
    url = f"{API_BASE}/simple/price"
    params = {"ids": ",".join(COINS), "vs_currencies": "usd"}
    data = safe_get(url, params)
    rows = []
    for coin in COINS:
        price = data.get(coin, {}).get("usd", None)
        if price is not None:
            rows.append({"coin": coin, "price_usd": float(price), "timestamp": datetime.utcnow()})
    return pd.DataFrame(rows)

@st.cache_data(ttl=300)
def fetch_historical_data(coin: str, days=360):
    """Fetch historical price data for a coin."""
    url = f"{API_BASE}/coins/{coin}/market_chart"
    params = {"vs_currency": "usd", "days": days}
    payload = safe_get(url, params)
    prices = payload.get("prices", [])
    if not prices:
        return pd.DataFrame(columns=["timestamp", "price_usd"])
    df = pd.DataFrame(prices, columns=["timestamp", "price_usd"])
    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms", utc=True)
    df["price_usd"] = pd.to_numeric(df["price_usd"], errors="coerce")
    return df.dropna(subset=["price_usd"]).reset_index(drop=True)
