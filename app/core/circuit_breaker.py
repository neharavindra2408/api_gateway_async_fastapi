# If an API keeps failing:Stop calling it temporarily & return fallback instead
from app.core.redis import redis_client

FAIL_LIMIT = 3
BLOCK_TIME = 30  # seconds

async def is_service_blocked(service_name: str):
    key = f"cb:{service_name}:failures"
    failures = await redis_client.get(key)

    return failures and int(failures) >= FAIL_LIMIT


async def record_failure(service_name: str):
    key = f"cb:{service_name}:failures"

    pipe = redis_client.pipeline()
    pipe.incr(key, 1)
    pipe.expire(key, BLOCK_TIME)
    await pipe.execute()


async def reset_failures(service_name: str):
    key = f"cb:{service_name}:failures"
    await redis_client.delete(key)
FAIL_LIMIT = 3
BLOCK_TIME = 30  # seconds

async def is_service_blocked(service_name: str):
    key = f"cb:{service_name}:failures"
    failures = await redis_client.get(key)

    return failures and int(failures) >= FAIL_LIMIT


async def record_failure(service_name: str):
    key = f"cb:{service_name}:failures"

    pipe = redis_client.pipeline()
    pipe.incr(key, 1)
    pipe.expire(key, BLOCK_TIME)
    await pipe.execute()


async def reset_failures(service_name: str):
    key = f"cb:{service_name}:failures"
    await redis_client.delete(key)