import pandas as pd
import joblib

MODEL_PATH = "models/random_forest_fx.pkl"
DATA_PATH = "data/features/EURUSD_M5_features.csv"

def generate_signals():
    model = joblib.load(MODEL_PATH)
    df = pd.read_csv(DATA_PATH)

    features = ['rsi', 'ema_50', 'atr']
    probs = model.predict_proba(df[features])[:, 1]

    df['buy_signal'] = probs > 0.6
    df['sell_signal'] = probs < 0.4

    print(df[['time', 'buy_signal', 'sell_signal']].tail())

if __name__ == "__main__":
    generate_signals()
