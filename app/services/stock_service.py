import httpx
from app.core.config import settings
from app.core.logging import logger
from app.core.circuit_breaker import (
    is_service_blocked,
    record_failure,
    reset_failures
)

async def get_stock():
    url = "https://www.alphavantage.co/query"

    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": "IBM",
        "apikey": settings.STOCK_API_KEY
    }

    if await is_service_blocked("stocks"):
        return {"symbol": "N/A", "status": "service temporarily unavailable"}

    try:
        async with httpx.AsyncClient(timeout=3.0) as client:
            response = await client.get(url, params=params)
            data = response.json()

        quote = data.get("Global Quote", {})
        await reset_failures("stocks")

        return {
            "symbol": quote.get("01. symbol", "N/A"),
            "price": quote.get("05. price", "N/A")
        }

    except Exception as e:
        await record_failure("stocks")
        logger.error(f"Stock API failed: {e}")
        return {
            "symbol": "N/A",
            "price": "N/A"
        }