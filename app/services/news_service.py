import httpx
from app.core.config import settings
from app.core.logging import logger
from app.core.circuit_breaker import (
    is_service_blocked,
    record_failure,
    reset_failures
)

async def get_news():
    url = "https://newsapi.org/v2/top-headlines"

    params = {
        "country": "us",
        "apiKey": settings.NEWS_API_KEY
    }

    if await is_service_blocked("news"):
        return {"title": "N/A", "status": "service temporarily unavailable"}

    try:
        async with httpx.AsyncClient(timeout=3.0) as client:
            response = await client.get(url, params=params)
            data = response.json()

        articles = data.get("articles", [])[:5]
        await reset_failures("news")

        return [
            {
                "title": article.get("title"),
                "source": article.get("source", {}).get("name")
            }
            for article in articles
        ]

    except Exception as e:
        await record_failure("news")
        logger.error(f"News API failed: {e}")
        return [{"title": "No news available", "source": "fallback"}]