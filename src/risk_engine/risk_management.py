def calculate_position_size(balance, risk_percent, stop_loss_pips, pip_value=10):
    risk_amount = balance * (risk_percent / 100)
    lot_size = risk_amount / (stop_loss_pips * pip_value)
    return round(lot_size, 2)

if __name__ == "__main__":
    lot = calculate_position_size(balance=10000, risk_percent=1, stop_loss_pips=20)
    print("Recommended Lot Size:", lot)
