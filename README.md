<p align="center">
  <img src="assets/dashboard_overview.png" alt="CryptoPredictor Dashboard" width="900"/>
</p>

<h1 align="center">💎 CryptoPredictor</h1>

<p align="center">
  <strong>Real-time cryptocurrency analytics, AI-powered forecasting, and market intelligence — in a single premium dashboard.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue?style=flat-square&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-1.x-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Scikit--learn-MLP-F7931E?style=flat-square&logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/Prophet-Meta%20AI-0467DF?style=flat-square" />
  <img src="https://img.shields.io/badge/Data-CoinGecko-8DC63F?style=flat-square" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" />
</p>

---

## ✨ Overview

**CryptoPredictor** is a production-ready, full-stack analytics dashboard built with Python and Streamlit. It combines **real-time market data**, **AI-driven price forecasting**, and **professional technical analysis** into a sleek, glassmorphic web interface.

Whether you're a casual observer or an active trader, CryptoPredictor gives you the intelligence layer to understand the market at a glance.

---

## 🖥️ Screenshots

<table>
  <tr>
    <td align="center"><b>📊 Dashboard Overview</b></td>
    <td align="center"><b>📈 Market Momentum & Volume</b></td>
  </tr>
  <tr>
    <td><img src="assets/dashboard_overview.png" width="480"/></td>
    <td><img src="assets/market_momentum.png" width="480"/></td>
  </tr>
  <tr>
    <td align="center"><b>🔮 AI Predictive Intelligence</b></td>
    <td align="center"><b>🔍 Advanced Technical Indicators</b></td>
  </tr>
  <tr>
    <td><img src="assets/ai_forecasting.png" width="480"/></td>
    <td><img src="assets/technical_indicators.png" width="480"/></td>
  </tr>
</table>

---

## 🚀 Features

### 📊 Real-Time Market Intelligence
- **Live price tracking** for Bitcoin, Ethereum, Cardano, Solana, and Dogecoin via CoinGecko API
- **24h Volume** analysis with dual-axis price/volume charts
- **Fear & Greed Index** — real-time market sentiment gauge from Alternative.me
- Glassmorphic metric cards with **directional price delta** (▲/▼) indicators

### 🔮 AI Forecasting Engine (3 Models)
| Model | Type | Best For |
|---|---|---|
| **ARIMA** | Statistical | Stable, interpretable short-term forecasts |
| **Prophet** | Bayesian | Seasonal patterns and trend breakpoints |
| **Neural Network (MLP)** | Deep Learning | Non-linear, pattern-based predictions |

- 30-day horizon forecasts with upper/lower confidence bands (Prophet)
- Auto model-detect spinner with inline **plain-English model explanations**

### 🔍 Technical Analysis Overlays
- **SMA (Simple Moving Average)** — trend identification over 14 periods
- **EMA (Exponential Moving Average)** — faster-reacting moving average
- **RSI (Relative Strength Index)** — momentum oscillator with overbought/oversold levels
- Expandable **indicator glossary** directly in the dashboard

### 🎨 Premium UI/UX
- Glassmorphism dark-mode design with **neon glow containers**
- **Pulsing "Live Data"** status badge
- **Interactive toggles** for analytical overlays
- Fully responsive layout with smooth hover micro-animations
- Custom Inter typography and a consistent CSS design-token system

---

## 🏗️ Architecture

```
crypto-predictor/
├── app.py                    # Main Streamlit application entry point
├── requirements.txt          # Project dependencies
│
├── models/                   # Forecasting model implementations
│   ├── arima_model.py        # ARIMA time-series model
│   ├── prophet_model.py      # Facebook Prophet model
│   └── fallback_model.py     # MLP Neural Network (scikit-learn)
│
├── utils/
│   ├── fetch_data.py         # CoinGecko & Fear/Greed API clients
│   ├── preprocess.py         # Time-series data preparation
│   ├── indicators.py         # SMA, EMA, RSI calculation logic
│   ├── visualization.py      # Plotly chart builders
│   ├── ui_styles.py          # Custom CSS + Streamlit UI components
│   └── config.py             # Asset list & API config
│
└── pipeline/
    └── data_pipeline.py      # Data pipeline utilities
```

---

## 🤖 Models in Depth

### ARIMA (AutoRegressive Integrated Moving Average)
A classic statistical model that decomposes price history into *autoregressive*, *integrated* (differencing for stationarity), and *moving average* components. Reliable, transparent, and fast to fit on time-series data.

### Prophet (Meta AI)
Developed by Facebook's Core Data Science team, Prophet is designed for business time-series with strong seasonal effects. It handles missing data and holiday effects natively and produces interpretable changepoint detection.

### Neural Network — MLP Regressor (scikit-learn)
A multi-layer perceptron trained on **60-day rolling windows** of price history. Features:
- `StandardScaler` normalization of inputs and outputs
- Two hidden layers (50 neurons each) with ReLU activation
- Adam optimizer with 500 training iterations
- One-step-ahead autoregressive multi-step forecasting

> **Why MLP over LSTM?** TensorFlow-based LSTM models caused binary conflicts on macOS. The MLP provides equivalent sequence learning capability with zero dependency overhead.

---

## 📡 Data Sources

| Source | Data | Endpoint |
|---|---|---|
| **CoinGecko** | Historical prices, volumes, live prices | `/coins/{id}/market_chart` |
| **Alternative.me** | Fear & Greed Index | `api.alternative.me/fng` |

Data is cached with `@st.cache_data` (TTL: 5 min for prices, 1 hr for sentiment).

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | Streamlit, custom CSS (Glassmorphism) |
| **Charts** | Plotly (interactive, dark-themed) |
| **Statistical Models** | statsmodels (ARIMA), Prophet |
| **ML Model** | scikit-learn MLPRegressor |
| **Data** | pandas, numpy |
| **APIs** | CoinGecko REST, Alternative.me REST |
| **Language** | Python 3.9+ |

---

## ⚡ Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/your-username/crypto-predictor.git
cd crypto-predictor

# 2. Create a virtual environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch the dashboard
streamlit run app.py
```

Open **http://localhost:8501** and select your asset, horizon, and model from the sidebar.

---

## 📦 Dependencies

```
streamlit          # Dashboard framework
pandas             # Data manipulation
numpy              # Numerical computing
plotly             # Interactive charting
prophet            # Meta's time-series forecasting
statsmodels        # ARIMA modelling
scikit-learn       # MLP neural network
requests           # HTTP API clients
```

---

## 🗺️ Roadmap

- [ ] Portfolio tracker with multi-asset comparison
- [ ] Backtesting module (model accuracy on historical forecasts)
- [ ] Telegram / Slack alert integrations
- [ ] WebSocket streaming for tick-level data
- [ ] Crypto news sentiment NLP feed

---

## 📄 License

MIT © 2025 — Built with ❤️ using Python, Streamlit, and a passion for data.

---

<p align="center">
  <sub>Data provided by CoinGecko · Sentiment by Alternative.me · Not financial advice.</sub>
</p>
