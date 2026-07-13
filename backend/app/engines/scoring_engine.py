def score(row: dict) -> dict:
    amv_pct = max(0.0, float(row.get("amv_pct") or 0) * 100)
    amv_5d = max(0.0, float(row.get("amv_5d_pct") or 0) * 100)
    amount_ratio = float(row.get("amount_ratio_20") or 1)
    advance_ratio = float(row.get("advance_ratio") or 0.5)
    activity = min(12, amv_pct / 4.3 * 12) + min(6, amv_5d / 10 * 6) + min(6, amount_ratio / 1.5 * 6) + min(6, advance_ratio * 6)
    close = float(row.get("close") or 0); ma20 = float(row.get("ma20") or 0); ma60 = float(row.get("ma60") or 0); slope = float(row.get("ma60_slope") or 0); dev = abs(float(row.get("ma60_deviation") or 0))
    trend = (15 if ma60 and close > ma60 else 0) + max(0, min(15, (slope + 0.001) / 0.002 * 15)) + (5 if ma20 and ma60 and ma20 > ma60 else 0) + (5 if dev < 0.08 else 2)
    dif = float(row.get("dif") or 0); dea = float(row.get("dea") or 0); hist = float(row.get("macd_hist") or 0)
    macd = (10 if dif > 0 and dea > 0 else 3 if dif > dea else 0) + (8 if dif > dea else 0) + (7 if hist > 0 else 0)
    data_quality = min(5, max(0, float(row.get("data_quality_score") or 1) * 5))
    total = min(100, activity + trend + macd + data_quality)
    return {"score": round(total, 2), "components": {"activity": round(activity, 2), "trend": round(trend, 2), "macd": round(macd, 2), "data_quality": round(data_quality, 2)}}
