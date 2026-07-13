from enum import Enum
import pandas as pd

class MacdState(str, Enum):
    ABOVE_ZERO_BULL = "above_zero_bull"
    BELOW_ZERO_GOLDEN_CROSS = "below_zero_golden_cross"
    ABOVE_ZERO_DEAD_CROSS = "above_zero_dead_cross"
    BELOW_ZERO_BEAR = "below_zero_bear"
    NEUTRAL = "neutral"

def macd(close: pd.Series, fast: int = 12, slow: int = 26, signal: int = 9) -> pd.DataFrame:
    close = close.astype(float)
    dif = close.ewm(span=fast, adjust=False).mean() - close.ewm(span=slow, adjust=False).mean()
    dea = dif.ewm(span=signal, adjust=False).mean()
    hist = 2 * (dif - dea)
    return pd.DataFrame({"dif": dif, "dea": dea, "macd_hist": hist})

def classify_macd(dif: float, dea: float, hist: float) -> MacdState:
    if dif > 0 and dea > 0 and dif > dea and hist > 0:
        return MacdState.ABOVE_ZERO_BULL
    if dif > dea and dif < 0:
        return MacdState.BELOW_ZERO_GOLDEN_CROSS
    if dif < dea and dif > 0:
        return MacdState.ABOVE_ZERO_DEAD_CROSS
    if dif < 0 and dea < 0 and dif < dea:
        return MacdState.BELOW_ZERO_BEAR
    return MacdState.NEUTRAL
