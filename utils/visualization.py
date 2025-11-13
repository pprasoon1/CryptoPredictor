# utils/visualization.py
import plotly.graph_objects as go

def plot_forecast(ts, forecast, coin, model_name="ARIMA"):
    fig = go.Figure()
    if ts is not None and not ts.empty:
        fig.add_trace(go.Scatter(
            x=ts["ds"], y=ts["y"], mode="lines+markers", name="Historical"
        ))
    if forecast is not None and not forecast.empty:
        fig.add_trace(go.Scatter(
            x=forecast["ds"], y=forecast["yhat"], mode="lines", name=f"{model_name} Forecast"
        ))
    fig.update_layout(
        title=f"{coin.capitalize()} Price Forecast ({model_name})",
        xaxis_title="Date",
        yaxis_title="Price (Scaled 1e3 USD)",
        template="plotly_white"
    )
    return fig
