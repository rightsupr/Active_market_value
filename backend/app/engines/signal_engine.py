from enum import Enum
from pydantic import BaseModel

class MarketRegime(str, Enum):
    ATTACK_CONFIRMED = "attack_confirmed"
    ATTACK_WATCH = "attack_watch"
    TREND_REPAIR = "trend_repair"
    BELOW_ZERO_REBOUND = "below_zero_rebound"
    FALSE_BREAKOUT_RISK = "false_breakout_risk"
    BEAR_CONTINUATION_RISK = "bear_continuation_risk"
    NEUTRAL = "neutral"
    DATA_INSUFFICIENT = "data_insufficient"

class SignalResult(BaseModel):
    regime: MarketRegime
    confidence: float
    reasons: list[str]
    triggered_rules: list[str]

LABELS = {
    MarketRegime.ATTACK_CONFIRMED: "进攻确认",
    MarketRegime.ATTACK_WATCH: "进攻观察",
    MarketRegime.TREND_REPAIR: "趋势修复",
    MarketRegime.BELOW_ZERO_REBOUND: "水下反弹",
    MarketRegime.FALSE_BREAKOUT_RISK: "假突破风险",
    MarketRegime.BEAR_CONTINUATION_RISK: "下跌中继风险",
    MarketRegime.NEUTRAL: "弱势震荡/中性",
    MarketRegime.DATA_INSUFFICIENT: "数据不足",
}

def classify(row: dict, threshold_pct: float = 4.3, flat_threshold: float = 0.00015, negative_distance: float = -0.08) -> SignalResult:
    need = ["amv_pct", "close", "ma60", "ma60_slope", "dif", "dea", "macd_hist"]
    if any(row.get(k) is None for k in need):
        return SignalResult(regime=MarketRegime.DATA_INSUFFICIENT, confidence=0.0, reasons=["核心指标不足，暂不发布信号"], triggered_rules=["data_insufficient"])
    amv_pct = float(row["amv_pct"]) * 100
    close = float(row["close"]); ma60 = float(row["ma60"]); slope = float(row["ma60_slope"])
    dif = float(row["dif"]); dea = float(row["dea"]); hist = float(row["macd_hist"])
    deviation = float(row.get("ma60_deviation") or (close / ma60 - 1))
    event = amv_pct >= threshold_pct
    reasons = [f"活跃市值单日变化{amv_pct:.2f}%，{'超过' if event else '未超过'}{threshold_pct:.1f}%阈值"]
    reasons.append(f"价格{'位于' if close > ma60 else '仍在'}60日均线{'上方' if close > ma60 else '下方'}，乖离率{deviation*100:.2f}%")
    reasons.append(f"60日均线斜率为{slope:.6f}")
    reasons.append(f"MACD DIF={dif:.2f}、DEA={dea:.2f}、柱体={hist:.2f}")
    if event and deviation <= negative_distance and dif < 0 and dea < 0 and slope < 0:
        return SignalResult(regime=MarketRegime.BEAR_CONTINUATION_RISK, confidence=0.86, reasons=reasons, triggered_rules=["bear_continuation_risk"])
    if close > ma60 and slope < 0 and dif < 0 and int(row.get("days_above_ma60", 99)) <= 3:
        return SignalResult(regime=MarketRegime.FALSE_BREAKOUT_RISK, confidence=0.78, reasons=reasons, triggered_rules=["false_breakout_risk"])
    if event and close > ma60 and slope >= flat_threshold and dif > 0 and dea > 0 and hist > 0:
        return SignalResult(regime=MarketRegime.ATTACK_CONFIRMED, confidence=0.9, reasons=reasons, triggered_rules=["attack_confirmed"])
    if event and close > ma60 and slope >= flat_threshold and dif > dea and dif > -abs(close) * 0.002:
        return SignalResult(regime=MarketRegime.ATTACK_WATCH, confidence=0.75, reasons=reasons, triggered_rules=["attack_watch"])
    if close > ma60 and slope >= -flat_threshold and hist > 0 and float(row.get("amv_pct") or 0) > 0:
        return SignalResult(regime=MarketRegime.TREND_REPAIR, confidence=0.68, reasons=reasons, triggered_rules=["trend_repair"])
    if event and dif < 0 and (close <= ma60 or slope < 0):
        return SignalResult(regime=MarketRegime.BELOW_ZERO_REBOUND, confidence=0.72, reasons=reasons, triggered_rules=["below_zero_rebound"])
    return SignalResult(regime=MarketRegime.NEUTRAL, confidence=0.5, reasons=reasons, triggered_rules=["neutral"])
