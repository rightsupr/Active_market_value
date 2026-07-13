import numpy as np
import pandas as pd

def cn_sma(series: pd.Series, n: int, m: int = 1) -> pd.Series:
    if n <= 0 or m <= 0 or m > n:
        raise ValueError("Require 0 < m <= n")
    values = series.astype(float).to_numpy()
    out = np.full(len(values), np.nan, dtype=float)
    first_valid = np.flatnonzero(~np.isnan(values))
    if len(first_valid) == 0:
        return pd.Series(out, index=series.index)
    start = first_valid[0]
    out[start] = values[start]
    for i in range(start + 1, len(values)):
        x = values[i]
        prev = out[i - 1]
        out[i] = prev if np.isnan(x) else (m * x + (n - m) * prev) / n
    return pd.Series(out, index=series.index)
