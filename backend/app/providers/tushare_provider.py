from tenacity import retry, stop_after_attempt, wait_fixed
from app.core.config import get_settings

class TushareProvider:
    name = "tushare"
    def __init__(self, token: str | None = None):
        self.token = token if token is not None else get_settings().tushare_token
        self._pro = None
    @property
    def pro(self):
        if not self.token:
            raise RuntimeError("TUSHARE_TOKEN is not configured")
        if self._pro is None:
            import tushare as ts
            self._pro = ts.pro_api(self.token)
        return self._pro
    @retry(stop=stop_after_attempt(3), wait=wait_fixed(1))
    def stock_basic(self):
        return self.pro.stock_basic(exchange="", list_status="L", fields="ts_code,symbol,name,market,exchange,list_date,delist_date")
    def daily(self, trade_date: str):
        df = self.pro.daily(trade_date=trade_date, fields="ts_code,trade_date,open,high,low,close,pre_close,pct_chg,vol,amount")
        df["amount_yuan"] = df["amount"].astype(float) * 1000
        df["volume_shares"] = df["vol"].astype(float) * 100
        return df
    def daily_basic(self, trade_date: str):
        df = self.pro.daily_basic(trade_date=trade_date, fields="ts_code,trade_date,close,turnover_rate,turnover_rate_f,float_share,free_share,total_mv,circ_mv")
        df["total_mv_yuan"] = df["total_mv"].astype(float) * 10000
        df["circ_mv_yuan"] = df["circ_mv"].astype(float) * 10000
        return df
    def index_daily(self, ts_code: str, start_date: str, end_date: str):
        return self.pro.index_daily(ts_code=ts_code, start_date=start_date, end_date=end_date)
    def concept_names(self):
        return self.pro.ths_index(exchange="A", type="N")
    def concept_members(self, symbol: str):
        return self.pro.ths_member(ts_code=symbol)
