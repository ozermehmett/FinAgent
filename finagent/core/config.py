import os
from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()


class Settings(BaseSettings):
    OPENAI_API_KEY: str
    NEWSAPI_KEY: str | None = None
    NEWSAPI_DAILY_LIMIT: int = 100
    DEFAULT_PRICE_PERIOD: str = "1y"
    DEFAULT_RSI_PERIOD: int = 14
    DEFAULT_MACD_FAST: int = 12
    DEFAULT_MACD_SLOW: int = 26
    DEFAULT_MACD_SIGNAL: int = 9
    CHART_SAVE_PATH: str = "static/charts"

    class Config:
        env_file = ".env"


settings = Settings()
