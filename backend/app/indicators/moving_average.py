import numpy as np
import pandas as pd

def moving_average(close: pd.Series, window: int) -> pd.Series:
    return close.astype(float).rolling(window, min_periods=window).mean()

def normalized_slope(values) -> float:
    arr = np.asarray(values, dtype=float)
    arr = arr[~np.isnan(arr)]
    if len(arr) < 2:
        return float("nan")
    mean_value = float(np.mean(arr))
    if mean_value == 0:
        return 0.0
    slope = float(np.polyfit(np.arange(len(arr), dtype=float), arr, 1)[0])
    return slope / mean_value

def rolling_normalized_slope(series: pd.Series, window: int = 10) -> pd.Series:
    return series.rolling(window, min_periods=window).apply(normalized_slope, raw=True)
