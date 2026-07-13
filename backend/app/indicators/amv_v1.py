import pandas as pd
from .cn_sma import cn_sma

def amv_v1(amount_yuan: pd.Series, n: int = 10, m: int = 1) -> pd.DataFrame:
    amv_value = cn_sma(amount_yuan.astype(float) / 1e8, n=n, m=m)
    return pd.DataFrame({
        "amv_value": amv_value,
        "amv_pct": amv_value.pct_change(),
        "amv_5d_pct": amv_value.pct_change(5),
    })

def amount_ratio_20(amount_yuan: pd.Series) -> pd.Series:
    median20 = amount_yuan.astype(float).rolling(20, min_periods=5).median()
    return amount_yuan / median20
