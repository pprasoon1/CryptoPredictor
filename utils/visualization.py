# utils/visualization.py
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd

# Premium Color Palette
COLORS = {
    'price': '#60A5FA',    # Bright blue
    'volume': '#334155',   # Slate
    'forecast': '#A78BFA', # Purple
    'historical': '#94A3B8', # Slate gray
    'grid': 'rgba(255, 255, 255, 0.1)',
    'background': 'rgba(0,0,0,0)',
    'text': '#E2E8F0'
}

def plot_forecast(ts, forecast, coin, model_name="ARIMA"):
    """Plot price with forecast using a premium dark theme."""
    fig = go.Figure()
    
    if ts is not None and not ts.empty:
        if "ds" in ts.columns and "y" in ts.columns:
            x_vals, y_vals = ts["ds"], ts["y"]
        elif "timestamp" in ts.columns and "price_usd" in ts.columns:
            x_vals, y_vals = ts["timestamp"], ts["price_usd"]
        
        fig.add_trace(go.Scatter(
            x=x_vals, y=y_vals, mode="lines", 
            name="Historical Data", line=dict(color=COLORS['historical'], width=2)
        ))
    
    if forecast is not None and not forecast.empty:
        fig.add_trace(go.Scatter(
            x=forecast["ds"], y=forecast["yhat"], mode="lines", 
            name=f"{model_name} Forecast", line=dict(color=COLORS['forecast'], width=3)
        ))
        # Add fill between upper/lower if available (for Prophet)
        if 'yhat_upper' in forecast.columns:
             fig.add_trace(go.Scatter(
                x=forecast["ds"], y=forecast["yhat_upper"], mode="lines",
                line=dict(width=0), showlegend=False
            ))
             fig.add_trace(go.Scatter(
                x=forecast["ds"], y=forecast["yhat_lower"], mode="lines",
                line=dict(width=0), fill='tonexty', fillcolor='rgba(167, 139, 250, 0.2)',
                showlegend=False
            ))

    fig.update_layout(
        title=dict(text=f"{coin.capitalize()} Price Prediction", font=dict(size=24, color=COLORS['text'])),
        xaxis=dict(gridcolor=COLORS['grid'], tickfont=dict(color=COLORS['text'])),
        yaxis=dict(gridcolor=COLORS['grid'], tickfont=dict(color=COLORS['text'])),
        paper_bgcolor=COLORS['background'],
        plot_bgcolor=COLORS['background'],
        legend=dict(font=dict(color=COLORS['text'])),
        hovermode="x unified",
        margin=dict(l=0, r=0, t=60, b=0)
    )
    return fig

def plot_historical_with_volume(df, coin):
    """Plot price and volume together using a premium layout."""
    fig = make_subplots(rows=2, cols=1, shared_xaxes=True, 
                        vertical_spacing=0.05, row_heights=[0.7, 0.3])

    # Price Line
    fig.add_trace(go.Scatter(
        x=df["timestamp"], y=df["price_usd"], 
        mode="lines", name="Price (USD)", 
        line=dict(color=COLORS['price'], width=2)
    ), row=1, col=1)

    # Volume Bars
    fig.add_trace(go.Bar(
        x=df["timestamp"], y=df["volume"], 
        name="Volume", marker_color=COLORS['volume'],
        opacity=0.5
    ), row=2, col=1)

    fig.update_layout(
        title=dict(text=f"{coin.capitalize()} Market Analysis", font=dict(size=24, color=COLORS['text'])),
        xaxis2=dict(title="Date", gridcolor=COLORS['grid'], tickfont=dict(color=COLORS['text'])),
        yaxis=dict(title="Price (USD)", gridcolor=COLORS['grid'], tickfont=dict(color=COLORS['text'])),
        yaxis2=dict(title="Volume", gridcolor=COLORS['grid'], tickfont=dict(color=COLORS['text'])),
        paper_bgcolor=COLORS['background'],
        plot_bgcolor=COLORS['background'],
        showlegend=False,
        hovermode="x unified",
        margin=dict(l=0, r=0, t=60, b=0),
        height=600
    )
    return fig

def plot_fear_greed_gauge(value, classification):
    """Plot a premium gauge for Fear & Greed index."""
    colors = {
        "Extreme Fear": "#EF4444",
        "Fear": "#F97316",
        "Neutral": "#EAB308",
        "Greed": "#84CC16",
        "Extreme Greed": "#10B981"
    }
    
    fig = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = value,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': f"Market Sentiment: {classification}", 'font': {'color': COLORS['text'], 'size': 18}},
        gauge = {
            'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': COLORS['text']},
            'bar': {'color': colors.get(classification, "#6366F1")},
            'bgcolor': "rgba(255,255,255,0.05)",
            'borderwidth': 2,
            'bordercolor': "rgba(255,255,255,0.1)",
            'steps': [
                {'range': [0, 25], 'color': 'rgba(239, 68, 68, 0.1)'},
                {'range': [25, 45], 'color': 'rgba(249, 115, 22, 0.1)'},
                {'range': [45, 55], 'color': 'rgba(234, 179, 8, 0.1)'},
                {'range': [55, 75], 'color': 'rgba(132, 204, 22, 0.1)'},
                {'range': [75, 100], 'color': 'rgba(16, 185, 129, 0.1)'}
            ],
        }
    ))
    
    fig.update_layout(
        paper_bgcolor=COLORS['background'],
        plot_bgcolor=COLORS['background'],
        font={'color': COLORS['text'], 'family': "Inter"},
        height=300,
        margin=dict(l=20, r=20, t=50, b=20)
    )
    return fig

def plot_indicators(df, coin, indicators):
    """Plot price with selected technical indicators."""
    fig = go.Figure()
    
    # Base Price
    fig.add_trace(go.Scatter(
        x=df["timestamp"], y=df["price_usd"], 
        mode="lines", name="Price", line=dict(color=COLORS['text'], width=2)
    ))
    
    if indicators.get('SMA') and 'SMA' in df.columns:
        fig.add_trace(go.Scatter(
            x=df["timestamp"], y=df["SMA"], 
            mode="lines", name="SMA (14)", line=dict(dash='dash', color='#F59E0B')
        ))
        
    if indicators.get('EMA') and 'EMA' in df.columns:
        fig.add_trace(go.Scatter(
            x=df["timestamp"], y=df["EMA"], 
            mode="lines", name="EMA (14)", line=dict(dash='dot', color='#EC4899')
        ))

    fig.update_layout(
        title=dict(text=f"{coin.capitalize()} Technical Indicators", font=dict(size=20, color=COLORS['text'])),
        xaxis=dict(gridcolor=COLORS['grid'], tickfont=dict(color=COLORS['text'])),
        yaxis=dict(gridcolor=COLORS['grid'], tickfont=dict(color=COLORS['text'])),
        paper_bgcolor=COLORS['background'],
        plot_bgcolor=COLORS['background'],
        hovermode="x unified",
        margin=dict(l=0, r=0, t=60, b=0)
    )
    return fig

def plot_rsi(df):
    """Plot RSI in a separate smaller chart."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df["timestamp"], y=df["RSI"], 
        mode="lines", name="RSI", line=dict(color='#F97316')
    ))
    
    fig.add_hline(y=70, line_dash="dash", line_color="#EF4444", annotation_text="Overbought")
    fig.add_hline(y=30, line_dash="dash", line_color="#10B981", annotation_text="Oversold")
    
    fig.update_layout(
        title=dict(text="Relative Strength Index (RSI)", font=dict(size=16, color=COLORS['text'])),
        xaxis=dict(gridcolor=COLORS['grid'], tickfont=dict(color=COLORS['text'])),
        yaxis=dict(gridcolor=COLORS['grid'], tickfont=dict(color=COLORS['text']), range=[0, 100]),
        paper_bgcolor=COLORS['background'],
        plot_bgcolor=COLORS['background'],
        height=250,
        margin=dict(l=10, r=10, t=40, b=10)
    )
    return fig