import time
from utils.fetch_data import fetch_current_prices

def run_data_pipeline(interval=300):
    while True:
        df = fetch_current_prices()
        df.to_csv("data/latest_prices.csv", index=False)
        print(f"[Updated] Latest prices saved at {time.ctime()}")
        time.sleep(interval)
