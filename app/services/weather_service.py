import httpx
from app.core.logging import logger
from app.core.circuit_breaker import (
    is_service_blocked,
    record_failure,
    reset_failures
)

async def get_weather():
    url = "https://api.open-meteo.com/v1/forecast"
    
    params = {
        "latitude": 26.85,   # Lucknow
        "longitude": 80.95,
        "current_weather": True
    }

    if await is_service_blocked("weather"):
        return {"temperature": "N/A", "status": "service temporarily unavailable"}

    try:
        async with httpx.AsyncClient(timeout=3.0) as client:
            response = await client.get(url, params=params)
            data = response.json()

        await reset_failures("weather")
        return {
            "temperature": data["current_weather"]["temperature"],
            "windspeed": data["current_weather"]["windspeed"]
        }

    except Exception as e:
        await record_failure("weather")
        logger.error(f"Weather API failed: {e}")
        return {
            "temperature": "N/A",
            "windspeed": "N/A"
        }