import os
import matplotlib
matplotlib.use("Agg")
import mplfinance as mpf
import pandas as pd
from finagent.core.config import settings


def save_candlestick_chart(df: pd.DataFrame, ticker: str) -> str:
    os.makedirs(settings.CHART_SAVE_PATH, exist_ok=True)
    path = f"{settings.CHART_SAVE_PATH}/{ticker}_candlestick.png"
    df_copy = df.set_index(pd.DatetimeIndex(df["Date"]))
    df_copy = df_copy[["Open", "High", "Low", "Close", "Volume"]]
    mpf.plot(df_copy, type="candle", volume=True, savefig=path)
    return path


def save_indicator_chart(df: pd.DataFrame, ticker: str, indicators: dict) -> str:
    os.makedirs(settings.CHART_SAVE_PATH, exist_ok=True)
    path = f"{settings.CHART_SAVE_PATH}/{ticker}_indicators.png"
    import matplotlib.pyplot as plt

    plt.figure(figsize=(10, 6))
    plt.plot(df["Date"], df["Close"], label="Close")
    if "RSI" in indicators:
        plt.plot(df["Date"], indicators["RSI"], label="RSI")
    plt.legend()
    plt.tight_layout()
    plt.savefig(path)
    plt.close()
    return path
