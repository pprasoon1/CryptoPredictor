import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

def choose_arima_order(ts):
  
    n = len(ts)
    if n < 30:
        return (1,1,1)
    elif n < 60:
        return (2,1,2)
    else:
        return (5,1,0)

def predict_arima(ts, steps=10):
    ts_arima = ts.copy()
    ts_arima["ds"] = pd.to_datetime(ts_arima["ds"]).dt.tz_localize(None)
    ts_arima["y"] = pd.to_numeric(ts_arima["y"], errors="coerce")
    ts_arima = ts_arima.dropna(subset=["y"])
    if len(ts_arima) < 10:
        print("[ARIMA] Not enough data points.")
        return None

    ts_arima.set_index("ds", inplace=True)
    order = choose_arima_order(ts_arima)

    try:
        model = ARIMA(ts_arima["y"], order=order)
        model_fit = model.fit()
        forecast_res = model_fit.get_forecast(steps=steps)
        pred = forecast_res.predicted_mean

        last_index = ts_arima.index[-1]
        freq = pd.infer_freq(ts_arima.index)
        if freq is None:
            freq = "D"
        future_index = pd.date_range(
            start=last_index + pd.tseries.frequencies.to_offset(freq),
            periods=steps,
            freq=freq
        )

        print(model_fit.summary())
        return pd.DataFrame({"ds": future_index, "yhat": pred.values})

    except Exception as e:
        print(f"[ARIMA] Forecast failed: {e}")
        return None
