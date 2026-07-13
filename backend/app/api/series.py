from fastapi import APIRouter
from app.api.demo_data import scope_frame
router = APIRouter(tags=["series"])
@router.get("/series/{scope_code}")
def series(scope_code: str, fields: str = "close,ma60,amv_value,amv_pct,dif,dea,macd_hist", start_date: str | None = None, end_date: str | None = None):
    df = scope_frame(scope_code)
    cols = ["trade_date"] + [f for f in fields.split(",") if f in df.columns]
    return {"scope_code": scope_code, "items": df[cols].where(df[cols].notna(), None).to_dict("records")}
