import pandas as pd
import ta
import os

RAW_PATH = "data/raw/EURUSD_M5.csv"
FEATURE_PATH = "data/features/EURUSD_M5_features.csv"
os.makedirs("data/features", exist_ok=True)

def build_features():
    df = pd.read_csv(RAW_PATH)

    df['rsi'] = ta.momentum.RSIIndicator(df['close'], window=14).rsi()
    df['ema_50'] = ta.trend.EMAIndicator(df['close'], window=50).ema_indicator()
    df['atr'] = ta.volatility.AverageTrueRange(
        df['high'], df['low'], df['close'], window=14
    ).average_true_range()

    df.dropna(inplace=True)
    df.to_csv(FEATURE_PATH, index=False)
    print(f"Features saved to {FEATURE_PATH}")

if __name__ == "__main__":
    build_features()
