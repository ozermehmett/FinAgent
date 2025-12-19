import pandas as pd
import numpy as np
from typing import Dict, Any, List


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


def detect_trend(series: pd.Series, window: int = 20) -> str:
    if len(series) < window:
        return "unknown"
    recent = series.tail(window)
    sma = recent.mean()
    last = recent.iloc[-1]
    slope = (recent.iloc[-1] - recent.iloc[0]) / window
    
    if slope > 0.5 and last > sma:
        return "uptrend"
    elif slope < -0.5 and last < sma:
        return "downtrend"
    else:
        return "sideways"


def find_support_resistance(series: pd.Series, window: int = 20) -> Dict[str, float]:
    if len(series) < window:
        return {"support": None, "resistance": None}
    recent = series.tail(window * 3)
    support = float(recent.min())
    resistance = float(recent.max())
    return {"support": round(support, 2), "resistance": round(resistance, 2)}


def generate_technical_signals(close: pd.Series, rsi: pd.Series, macd_dict: Dict[str, pd.Series]) -> List[str]:
    signals = []
    if len(close) < 2:
        return signals
    
    last_rsi = rsi.iloc[-1] if not pd.isna(rsi.iloc[-1]) else 50
    last_macd = macd_dict["macd"].iloc[-1] if not pd.isna(macd_dict["macd"].iloc[-1]) else 0
    last_signal = macd_dict["signal"].iloc[-1] if not pd.isna(macd_dict["signal"].iloc[-1]) else 0
    
    if last_rsi < 30:
        signals.append("RSI oversold - potential buy")
    elif last_rsi > 70:
        signals.append("RSI overbought - potential sell")
    
    if last_macd > last_signal and len(macd_dict["macd"]) > 2:
        prev_macd = macd_dict["macd"].iloc[-2]
        prev_signal = macd_dict["signal"].iloc[-2]
        if prev_macd <= prev_signal:
            signals.append("MACD bullish crossover - buy signal")
    
    if last_macd < last_signal and len(macd_dict["macd"]) > 2:
        prev_macd = macd_dict["macd"].iloc[-2]
        prev_signal = macd_dict["signal"].iloc[-2]
        if prev_macd >= prev_signal:
            signals.append("MACD bearish crossover - sell signal")
    
    return signals
