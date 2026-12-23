import pandas as pd
import numpy as np
import joblib
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from src.security_engine.encryption import encrypt_file

DATA_PATH = "data/features/EURUSD_M5_features.csv"
MODEL_PATH = "models/random_forest_fx.pkl"
os.makedirs("models", exist_ok=True)

def train():
    df = pd.read_csv(DATA_PATH)

    future_period = 5
    df['future_close'] = df['close'].shift(-future_period)
    df['target'] = (df['future_close'] > df['close']).astype(int)
    df.dropna(inplace=True)

    features = ['rsi', 'ema_50', 'atr']
    X = df[features]
    y = df['target']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=False
    )

    model = RandomForestClassifier(n_estimators=200, max_depth=6)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    print("Model Accuracy:", accuracy_score(y_test, preds))

    joblib.dump(model, MODEL_PATH)
    print(f"Model saved to {MODEL_PATH}")

    encrypt_file(MODEL_PATH, password="UltraSecureQuantKey")

if __name__ == "__main__":
    train()
