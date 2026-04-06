import asyncio
from app.services.weather_service import get_weather
from app.services.news_service import get_news
from app.services.stock_service import get_stock
from app.core.redis import redis_client
from app.core.logging import logger
import time
import json

CACHE_KEY = "aggregate_data"
CACHE_TTL = 60  # seconds

start = time.time()
async def aggregate_data():
    # 1. Check cache
    cached_data = await redis_client.get(CACHE_KEY)
    if cached_data:
        logger.info("Returning cached data...")
        return json.loads(cached_data)

    # 2. Fetch data concurrently
    logger.info("Fetching from APIs...")
    results = await asyncio.gather(
        get_weather(),
        get_news(),
        get_stock(),
        return_exceptions=True
    )
 
    end = time.time()
    print(f"Execution time: {end - start}")
    weather, news, stocks = results

    response = {
        "weather": weather if not isinstance(weather, Exception) else {"error": "weather failed"},
        "news": news if not isinstance(news, Exception) else {"error": "news failed"},
        "stocks": stocks if not isinstance(stocks, Exception) else {"error": "stocks failed"}
    }

    # 3. Store in cache
    await redis_client.set(
        CACHE_KEY,
        json.dumps(response),
        ex=CACHE_TTL
    )
    return response