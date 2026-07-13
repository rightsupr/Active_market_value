from fastapi import APIRouter
from app.api.demo_data import scope_frame
from app.core.config import get_settings
from app.engines.signal_engine import classify, LABELS
from app.engines.scoring_engine import score

router = APIRouter(tags=["dashboard"])

@router.get("/dashboard/{scope_code}")
def dashboard(scope_code: str, date: str | None = None):
    settings = get_settings(); df = scope_frame(scope_code)
    row = df.iloc[-1].where(df.iloc[-1].notna(), None).to_dict()
    signal = classify(row, threshold_pct=settings.event_threshold_pct)
    scoring = score(row)
    trade_date = str(row["trade_date"])
    return {
        "scope": {"code": scope_code, "name": "大盘" if scope_code == "market" else "AI综合", "trade_date": trade_date, "benchmark": "000001.SH" if scope_code == "market" else "AI_CUSTOM_FF"},
        "status": {"regime": signal.regime.value, "label": LABELS[signal.regime], "score": scoring["score"], "confidence": signal.confidence, "components": scoring["components"]},
        "activity": {"model": "v1", "value": row["amv_value"], "unit": "亿元", "day_change_pct": row["amv_pct"]*100, "five_day_change_pct": row["amv_5d_pct"]*100, "percentile_120": 0.88, "event_triggered": row["amv_pct"]*100 >= settings.event_threshold_pct, "event_threshold_pct": settings.event_threshold_pct},
        "trend": {"close": row["close"], "ma60": row["ma60"], "deviation_pct": row["ma60_deviation"]*100, "ma60_slope": row["ma60_slope"], "ma60_state": "rising" if row["ma60_slope"] > 0.00015 else "falling" if row["ma60_slope"] < -0.00015 else "flat"},
        "macd": {"dif": row["dif"], "dea": row["dea"], "hist": row["macd_hist"], "state": row["macd_state"]},
        "breadth": {"advance": row["advance_count"], "decline": row["decline_count"], "advance_ratio": row["advance_ratio"]},
        "reasons": signal.reasons,
        "data_quality": {"score": row["data_quality_score"], "provider": settings.data_provider_primary, "last_updated_at": f"{trade_date}T19:20:00+08:00"},
        "risk_notice": "本系统是市场状态检测与研究工具，不直接输出买入/卖出指令，不承诺预测收益。"
    }
