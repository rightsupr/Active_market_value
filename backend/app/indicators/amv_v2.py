import pandas as pd

def winner_at_price(chips_df: pd.DataFrame, price: float) -> float:
    if chips_df.empty:
        return 0.0
    return float(chips_df.loc[chips_df["price"].astype(float) <= price, "percent"].astype(float).sum() / 100.0)
