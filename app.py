import os
os.environ['KMP_DUPLICATE_LIB_OK'] = 'TRUE'

import streamlit as st
import pandas as pd
import warnings

from utils.fetch_data import fetch_historical_data, fetch_current_prices, fetch_fear_greed_index
from utils.preprocess import prepare_time_series, prepare_time_series_arima
from utils.visualization import (
    plot_forecast, plot_indicators, plot_rsi,
    plot_historical_with_volume, plot_fear_greed_gauge
)
from utils.indicators import calculate_sma, calculate_ema, calculate_rsi
from utils.ui_styles import (
    apply_custom_styles, hero_header, metric_card,
    section_block, fancy_divider
)
from models.arima_model import predict_arima
from models.prophet_model import predict_prophet
from models.fallback_model import predict_mlp
from utils.config import COINS

warnings.filterwarnings("ignore", category=UserWarning)
warnings.filterwarnings("ignore", category=FutureWarning)

# ── Page Config ─────────────────────────────────────────────────────
st.set_page_config(
    page_title="CryptoPredictor",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)
apply_custom_styles()

# ── Sidebar ──────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 💎 CryptoPredictor")
    st.markdown("<hr style='border-color:rgba(255,255,255,0.07); margin:8px 0 16px'>", unsafe_allow_html=True)

    st.header("⚙️ Market Selection")
    coin = st.selectbox("Asset", COINS, label_visibility="collapsed")
    days = st.slider("Historical Window (days)", 7, 365, 90)

    st.header("🔮 Model Engine")
    model_choice = st.radio(
        "Select Engine",
        ["ARIMA", "Prophet", "Neural Network (MLP)"],
        label_visibility="collapsed"
    )

    st.header("🔍 Technical Overlays")
    show_sma = st.toggle("SMA (14)", help="Simple Moving Average — trend direction")
    show_ema = st.toggle("EMA (14)", help="Exponential Moving Average — faster signals")
    show_rsi = st.toggle("RSI (14)", help="Relative Strength Index — momentum oscillator")

    st.markdown("<hr style='border-color:rgba(255,255,255,0.07); margin:16px 0 8px'>", unsafe_allow_html=True)
    st.caption("Data sourced from CoinGecko · Sentiment from Alternative.me")

# ── Data Fetching ────────────────────────────────────────────────────
@st.cache_data(ttl=600)
def get_dashboard_data(coin, days):
    try:
        live = fetch_current_prices()
        hist = fetch_historical_data(coin, days)
        fng  = fetch_fear_greed_index()
        return live, hist, fng
    except Exception as e:
        return pd.DataFrame(), pd.DataFrame(), None

live_data, df, fng_data = get_dashboard_data(coin, days)

if df.empty:
    st.warning("⚠️  No data available for the selected parameters. Try a different coin or range.")
    st.stop()

# ── Header ───────────────────────────────────────────────────────────
hero_header(coin)

# ── Metric Cards ─────────────────────────────────────────────────────
current_price = 0.0
delta_val = 0.0

if not live_data.empty:
    row = live_data[live_data['coin'] == coin]
    if not row.empty:
        current_price = row.iloc[0]['price_usd']
        first_price   = df.iloc[0]['price_usd']
        delta_val     = ((current_price - first_price) / first_price) * 100

vol_val = df.iloc[-1].get('volume', 0) or 0
vol_str = f"${vol_val/1e9:.2f}B" if vol_val > 1e9 else f"${vol_val/1e6:.2f}M"

col1, col2, col3, col4 = st.columns(4, gap="medium")

with col1:
    metric_card(
        "Current Price",
        f"${current_price:,.4f}",
        f"{abs(delta_val):.2f}% ({days}d)",
        delta_positive=(delta_val >= 0)
    )
with col2:
    metric_card("24h Volume", vol_str)
with col3:
    if fng_data:
        fng_pos = fng_data['value'] > 50
        metric_card(
            "Fear & Greed",
            fng_data['classification'],
            f"{fng_data['value']} / 100",
            delta_positive=fng_pos
        )
with col4:
    metric_card("AI Engine", model_choice, "Running")

# ── Section 1 — Market Momentum ──────────────────────────────────────
fancy_divider()

st.markdown('<div class="section-wrap">', unsafe_allow_html=True)
section_block("Market Momentum", "📊", f"{coin.capitalize()} — {days}-day price & volume")

col_chart, col_gauge = st.columns([3, 1], gap="medium")
with col_chart:
    st.plotly_chart(plot_historical_with_volume(df, coin), use_container_width=True)
with col_gauge:
    if fng_data:
        st.plotly_chart(
            plot_fear_greed_gauge(fng_data['value'], fng_data['classification']),
            use_container_width=True
        )
    else:
        st.info("Sentiment data unavailable.")

st.markdown('</div>', unsafe_allow_html=True)

# ── Section 2 — AI Forecasting ───────────────────────────────────────
fancy_divider()

st.markdown('<div class="section-wrap">', unsafe_allow_html=True)
section_block(
    "AI Predictive Intelligence", "🔮",
    f"Model: {model_choice}"
)

ts_prophet = prepare_time_series(df)
ts_arima   = prepare_time_series_arima(df)

with st.spinner(f"Running {model_choice} forecast…"):
    try:
        forecast = None
        if model_choice == "ARIMA":
            forecast = predict_arima(ts_arima)
        elif model_choice == "Prophet":
            forecast = predict_prophet(ts_prophet)
        elif model_choice == "Neural Network (MLP)":
            forecast = predict_mlp(df)

        if forecast is not None and not forecast.empty:
            hist_data = df if model_choice == "Neural Network (MLP)" else (
                ts_arima if model_choice == "ARIMA" else ts_prophet
            )
            st.plotly_chart(
                plot_forecast(hist_data, forecast, coin, model_choice),
                use_container_width=True
            )
        else:
            st.info("Forecast could not be generated for the selected parameters.")

    except Exception as e:
        st.error(f"Forecast engine error: {e}")

with st.expander("📖 How does this model work?"):
    model_desc = {
        "ARIMA": "ARIMA (AutoRegressive Integrated Moving Average) is a classic time-series model that captures trends and seasonality using statistical analysis of historical prices.",
        "Prophet": "Facebook Prophet is designed for time-series forecasting with strong seasonal effects and multiple seasonality periods. It handles missing data and outliers robustly.",
        "Neural Network (MLP)": "Multi-Layer Perceptron (MLP) is a feedforward neural network that learns non-linear price patterns across 60-day sequences using scikit-learn's optimised solver."
    }
    st.info(model_desc.get(model_choice, ""))

st.markdown('</div>', unsafe_allow_html=True)

# ── Section 3 — Technical Indicators ────────────────────────────────
fancy_divider()

st.markdown('<div class="section-wrap">', unsafe_allow_html=True)
section_block("Advanced Technical Indicators", "🔍", "Enable overlays from the sidebar")

if show_sma or show_ema or show_rsi:
    df_ta = df.copy()
    if show_sma: df_ta['SMA'] = calculate_sma(df_ta)
    if show_ema: df_ta['EMA'] = calculate_ema(df_ta)
    if show_rsi: df_ta['RSI'] = calculate_rsi(df_ta)

    c1, c2 = st.columns([2, 1], gap="medium")
    with c1:
        st.plotly_chart(
            plot_indicators(df_ta, coin, {'SMA': show_sma, 'EMA': show_ema}),
            use_container_width=True
        )
    with c2:
        if show_rsi:
            st.plotly_chart(plot_rsi(df_ta), use_container_width=True)
        else:
            st.markdown("#### Enable RSI")
            st.caption("Toggle **RSI (14)** in the sidebar to view the momentum oscillator.")

    with st.expander("💡 What do these indicators mean?"):
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            st.markdown("**SMA (Simple Moving Average)**")
            st.caption("Averages price over N periods. Smooths out noise to identify the underlying trend direction.")
        with col_b:
            st.markdown("**EMA (Exponential Moving Average)**")
            st.caption("Like SMA but gives more weight to recent prices — reacts faster to new market information.")
        with col_c:
            st.markdown("**RSI (Relative Strength Index)**")
            st.caption("Oscillates 0–100. Above 70 = overbought (potential sell signal). Below 30 = oversold (potential buy signal).")
else:
    st.markdown(
        """
        <div style="text-align:center; padding:48px 0; color:#64748B;">
            <div style="font-size:2.5rem;">🔍</div>
            <div style="font-size:1.1rem; font-weight:600; margin-top:12px;">No Overlays Active</div>
            <div style="font-size:0.875rem; margin-top:6px;">Enable SMA, EMA, or RSI from the sidebar settings to begin analysis.</div>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown('</div>', unsafe_allow_html=True)

# ── Footer ───────────────────────────────────────────────────────────
fancy_divider()
st.markdown(
    """
    <div style="text-align:center; color:#475569; font-size:0.8rem; padding:10px 0 30px;">
        CryptoPredictor &copy; 2025 &nbsp;·&nbsp; Powered by ARIMA, Prophet &amp; MLP 
        &nbsp;·&nbsp; Data: CoinGecko &amp; Alternative.me
    </div>
    """,
    unsafe_allow_html=True
)
