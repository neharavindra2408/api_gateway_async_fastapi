#Prevents numerous user requests from overwhelming the server:
#Allows:User → 10 requests/min 

from fastapi import Request, HTTPException
from app.core.redis import redis_client

RATE_LIMIT = 10  # requests
WINDOW = 60      # seconds

async def rate_limiter(request: Request):
    client_ip = request.client.host
    key = f"rate_limit:{client_ip}"

    current = await redis_client.get(key)

    if current and int(current) >= RATE_LIMIT:
        raise HTTPException(status_code=429, detail="Too many requests")

    pipe = redis_client.pipeline()
    pipe.incr(key, 1)
    pipe.expire(key, WINDOW)
    await pipe.execute()