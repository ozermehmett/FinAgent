import pandas as pd
import numpy as np
from typing import Dict, Any


def calculate_sma(series: pd.Series, window: int) -> pd.Series:
    return series.rolling(window=window).mean()


def calculate_ema(series: pd.Series, span: int) -> pd.Series:
    return series.ewm(span=span, adjust=False).mean()


def calculate_rsi(series: pd.Series, period: int = 14) -> pd.Series:
    delta = series.diff()
    up = delta.clip(lower=0)
    down = -1 * delta.clip(upper=0)
    ma_up = up.rolling(period).mean()
    ma_down = down.rolling(period).mean()
    rs = ma_up / (ma_down + 1e-9)
    rsi = 100 - (100 / (1 + rs))
    return rsi


def calculate_macd(series: pd.Series, fast: int = 12, slow: int = 26, signal: int = 9) -> Dict[str, pd.Series]:
    ema_fast = calculate_ema(series, fast)
    ema_slow = calculate_ema(series, slow)
    macd = ema_fast - ema_slow
    sig = macd.ewm(span=signal, adjust=False).mean()
    hist = macd - sig
    return {"macd": macd, "signal": sig, "hist": hist}


def calculate_bollinger(series: pd.Series, window: int = 20, stds: int = 2) -> Dict[str, pd.Series]:
    ma = series.rolling(window).mean()
    sd = series.rolling(window).std()
    upper = ma + (sd * stds)
    lower = ma - (sd * stds)
    return {"upper": upper, "middle": ma, "lower": lower}
