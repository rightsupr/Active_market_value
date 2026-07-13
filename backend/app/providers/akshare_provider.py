class AkShareProvider:
    name = "akshare"
    def _ak(self):
        import akshare as ak
        return ak
    def stock_basic(self):
        return self._ak().stock_info_a_code_name()
    def daily(self, trade_date: str):
        raise NotImplementedError("AKShare daily all-market requires per-symbol fetch; use bootstrap scripts")
    def daily_basic(self, trade_date: str):
        raise NotImplementedError("AKShare daily_basic fallback is not available in MVP")
    def index_daily(self, ts_code: str, start_date: str, end_date: str):
        symbol = ts_code.split(".")[0]
        return self._ak().stock_zh_index_daily_em(symbol=symbol)
    def concept_names(self):
        return self._ak().stock_board_concept_name_em()
    def concept_members(self, symbol: str):
        return self._ak().stock_board_concept_cons_em(symbol=symbol)
    def concept_hist(self, symbol: str, start_date: str, end_date: str):
        return self._ak().stock_board_concept_hist_em(symbol=symbol, period="daily", start_date=start_date, end_date=end_date, adjust="")
