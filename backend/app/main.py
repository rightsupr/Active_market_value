from fastapi import FastAPI
from app.api.dashboard import router as dashboard_router
from app.api.series import router as series_router
from app.api.signals import router as signals_router
from app.api.calibration import router as calibration_router
from app.api.health import router as health_router

app = FastAPI(title="Active Market Value Monitor", version="0.1.0")
app.include_router(dashboard_router, prefix="/api/v1")
app.include_router(series_router, prefix="/api/v1")
app.include_router(signals_router, prefix="/api/v1")
app.include_router(calibration_router, prefix="/api/v1")
app.include_router(health_router, prefix="/api/v1")

@app.get("/")
def root():
    return {"name": "Active Market Value Monitor", "disclaimer": "研究工具，不输出买卖指令，不承诺收益"}
