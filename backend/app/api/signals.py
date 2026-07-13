from fastapi import APIRouter
from app.api.demo_data import scope_frame
from app.engines.signal_engine import classify, LABELS
from app.core.config import get_settings
router = APIRouter(tags=["signals"])
@router.get("/signals/{scope_code}")
def signals(scope_code: str, page: int = 1, page_size: int = 20):
    settings = get_settings(); rows=[]
    for r in scope_frame(scope_code).tail(80).where(lambda x: x.notna(), None).to_dict("records"):
        sig = classify(r, settings.event_threshold_pct)
        if sig.regime.value != "data_insufficient":
            rows.append({"trade_date": str(r["trade_date"]), "regime": sig.regime.value, "label": LABELS[sig.regime], "reasons": sig.reasons})
    return {"items": rows[(page-1)*page_size:page*page_size], "total": len(rows)}
