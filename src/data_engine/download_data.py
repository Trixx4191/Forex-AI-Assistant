import pandas as pd
import requests
import os

API_KEY = os.getenv("OANDA_API_KEY")
ACCOUNT_ID =os.getenv("OANDA_ACCOUNT_ID")
BASE_URL = "https://api-fxpractice.oanda.com/v3"

symbol = "EUR_USD"
granularity = "M5"
count = 5000

headers = {
    "Authorization": f"Bearer {API_KEY}"
}

url = f"{BASE_URL}/instruments/{symbol}/candles"

params = {
    "granularity": granularity,
    "count": count,
    "price": "M"
}

response = requests.get(url, headers=headers, params=params)
data = response.json()

candles = data["candles"]

records = []
for c in candles:
    records.append({
        "time": c["time"],
        "open": float(c["mid"]["o"]),
        "high": float(c["mid"]["h"]),
        "low": float(c["mid"]["l"]),
        "close": float(c["mid"]["c"]),
        "volume": int(c["volume"])
    })

df = pd.DataFrame(records)

os.makedirs("data/raw", exist_ok=True)
df.to_csv("data/raw/EURUSD_M5.csv", index=False)

print(" Data saved to data/raw/EURUSD_M5.csv")
