from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    APP_NAME: str = os.getenv("APP_NAME", "API Gateway")
    NEWS_API_KEY: str = os.getenv("NEWS_API_KEY")
    STOCK_API_KEY: str = os.getenv("STOCK_API_KEY")
    DEBUG: bool = os.getenv("DEBUG", "False") == "True"
    REDIS_HOST: str = os.getenv("REDIS_HOST", "localhost")

settings = Settings()