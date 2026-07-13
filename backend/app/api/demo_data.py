import math
import pandas as pd
from app.indicators.amv_v1 import amv_v1, amount_ratio_20
from app.indicators.moving_average import moving_average, rolling_normalized_slope
from app.indicators.macd import macd, classify_macd

def scope_frame(scope_code: str) -> pd.DataFrame:
    dates = pd.bdate_range("2025-01-01", periods=180)
    base = 3200 if scope_code == "market" else 1000
    close = pd.Series([base + i*1.2 + math.sin(i/8)*55 for i in range(len(dates))], index=dates)
    amount = pd.Series([8e11 + math.sin(i/5)*1.2e11 + i*8e8 for i in range(len(dates))], index=dates)
    if scope_code.startswith("ai"):
        amount = amount * 0.18
        close = close * (1 + pd.Series([math.sin(i/15)*0.06 for i in range(len(dates))], index=dates))
    out = pd.DataFrame({"trade_date": dates.date, "close": close.values, "amount_yuan": amount.values})
    out["ma20"] = moving_average(out["close"], 20)
    out["ma60"] = moving_average(out["close"], 60)
    out["ma60_deviation"] = out["close"] / out["ma60"] - 1
    out["ma60_slope"] = rolling_normalized_slope(out["ma60"], 10)
    amv = amv_v1(out["amount_yuan"])
    out = pd.concat([out, amv], axis=1)
    out["amount_ratio_20"] = amount_ratio_20(out["amount_yuan"])
    m = macd(out["close"])
    out = pd.concat([out, m], axis=1)
    out["macd_state"] = [classify_macd(r.dif, r.dea, r.macd_hist).value for r in out.itertuples()]
    out["advance_count"] = 2800 if scope_code == "market" else 86
    out["decline_count"] = 2100 if scope_code == "market" else 61
    out["advance_ratio"] = out["advance_count"] / (out["advance_count"] + out["decline_count"])
    out["relative_strength"] = 0.0 if scope_code == "market" else 0.035
    out["data_quality_score"] = 0.97
    return out
