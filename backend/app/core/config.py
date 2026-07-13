from functools import lru_cache
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_env: str = "development"
    app_timezone: str = "Asia/Shanghai"
    database_url: str = "postgresql+psycopg://amv:amv@db:5432/amv"
    tushare_token: str = ""
    data_provider_primary: str = "tushare"
    data_provider_fallback: str = "akshare"
    log_level: str = "INFO"
    admin_api_key: str = "change-me"
    calculation_version: str = "rules-v1.0"
    event_threshold_pct: float = 4.3
    amv_smoothing_n: int = 10
    amv_smoothing_m: int = 1
    class Config:
        env_file = ".env"

@lru_cache
def get_settings() -> Settings:
    return Settings()
