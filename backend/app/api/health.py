from fastapi import APIRouter
router = APIRouter(tags=["health"])
@router.get("/health/data")
def data_health():
    return {"latest_trade_date": "demo", "missing_stock_count": 0, "amount_difference_ratio": None, "ai_coverage_ratio": 1.0, "status": "demo_ok"}
