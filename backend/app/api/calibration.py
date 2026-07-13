import io
import pandas as pd
from fastapi import APIRouter, UploadFile, File
from app.api.demo_data import scope_frame
from app.engines.calibration_engine import compare_calibration
router = APIRouter(tags=["calibration"])
@router.post("/calibration/import")
async def import_calibration(file: UploadFile = File(...)):
    content = await file.read(); df = pd.read_csv(io.BytesIO(content))
    if "date" not in df.columns or not ({"ths_amv_value", "ths_amv_pct"} & set(df.columns)):
        return {"ok": False, "error": "CSV must include date and at least one of ths_amv_value/ths_amv_pct"}
    return {"ok": True, "rows": len(df), "columns": list(df.columns)}
@router.post("/calibration/run")
def run_calibration(scope_code: str = "market"):
    model = scope_frame(scope_code).rename(columns={"trade_date": "date"})[["date", "amv_pct"]]
    external = model.copy(); external["external_pct"] = external["amv_pct"] * 0.95
    return compare_calibration(model, external[["date", "external_pct"]])
