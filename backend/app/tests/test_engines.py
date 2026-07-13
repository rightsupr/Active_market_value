from app.engines.signal_engine import classify, MarketRegime
from app.engines.scoring_engine import score

def base():
    return {"amv_pct": .05, "amv_5d_pct": .1, "amount_ratio_20": 1.5, "close": 110, "ma20": 105, "ma60": 100, "ma60_deviation": .1, "ma60_slope": .0002, "dif": 1, "dea": .5, "macd_hist": 1, "advance_ratio": .6, "data_quality_score": .98}

def test_attack_confirmed():
    assert classify(base()).regime == MarketRegime.ATTACK_CONFIRMED

def test_priority_bear_before_rebound():
    row = base(); row.update({"close": 90, "ma60": 100, "ma60_deviation": -.1, "ma60_slope": -.001, "dif": -2, "dea": -1, "macd_hist": -1})
    assert classify(row).regime == MarketRegime.BEAR_CONTINUATION_RISK

def test_score_components():
    out = score(base())
    assert out["score"] > 0
    assert set(out["components"]) == {"activity", "trend", "macd", "data_quality"}
