import math
import pandas as pd
from app.indicators.cn_sma import cn_sma
from app.indicators.amv_v1 import amv_v1
from app.indicators.amv_v2 import winner_at_price
from app.indicators.macd import macd, classify_macd, MacdState
from app.indicators.moving_average import moving_average, normalized_slope

def test_cn_sma_tdx_compatible():
    got = cn_sma(pd.Series([1,2,3]), 2, 1).round(4).tolist()
    assert got == [1.0, 1.5, 2.25]

def test_cn_sma_carries_nan():
    got = cn_sma(pd.Series([1,float('nan'),3]), 2, 1).tolist()
    assert got == [1.0, 1.0, 2.0]

def test_amv_v1_units_and_pct():
    out = amv_v1(pd.Series([1e8, 2e8]), n=2, m=1)
    assert out.loc[0, "amv_value"] == 1
    assert out.loc[1, "amv_value"] == 1.5
    assert out.loc[1, "amv_pct"] == 0.5

def test_winner_at_price():
    chips = pd.DataFrame({"price": [1,2,3], "percent": [10,20,30]})
    assert winner_at_price(chips, 2.5) == 0.3

def test_moving_average_and_slope():
    assert math.isnan(moving_average(pd.Series([1,2]), 3).iloc[-1])
    assert normalized_slope([1,2,3]) > 0

def test_macd_shape_and_state():
    df = macd(pd.Series(range(1,80)))
    assert {"dif", "dea", "macd_hist"}.issubset(df.columns)
    assert classify_macd(1, 0.5, 1) == MacdState.ABOVE_ZERO_BULL
