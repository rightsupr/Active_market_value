import pandas as pd

def event_backtest(df: pd.DataFrame, threshold_pct: float = 4.3, horizons=(5,10,20,30)) -> dict:
    events = df[df["amv_pct"].astype(float) * 100 >= threshold_pct].copy()
    out = {"sample_count": int(len(events)), "horizons": {}}
    for h in horizons:
        returns = []
        for idx in events.index:
            pos = df.index.get_loc(idx)
            if pos + h < len(df):
                returns.append(float(df.iloc[pos+h]["close"] / df.iloc[pos]["close"] - 1))
        s = pd.Series(returns, dtype=float)
        out["horizons"][str(h)] = {"median_return": None if s.empty else float(s.median()), "win_rate": None if s.empty else float((s > 0).mean())}
    return out
