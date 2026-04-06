from fastapi import APIRouter, HTTPException
from fastapi import Depends
from app.core.rate_limiter import rate_limiter
from app.services.weather_service import get_weather
from app.services.news_service import get_news
from app.services.stock_service import get_stock
from app.services.aggregator_service import aggregate_data
from fastapi.security import OAuth2PasswordRequestForm
from app.core.auth import authenticate_user, create_access_token, get_current_user

router = APIRouter()

@router.get("/health")
async def health_check():
    return {"status": "ok"}

@router.post("/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(form_data.username, form_data.password)

    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token({"sub": user["username"]})
    return {"access_token": token, "token_type": "bearer"}

@router.get("/weather")
async def weather():
    return await get_weather()

@router.get("/news")
async def news():
    return await get_news()

@router.get("/stocks")
async def stocks():
    return await get_stock()

@router.get("/aggregate")
async def aggregate(user=Depends(get_current_user),dep=Depends(rate_limiter)):
    return await aggregate_data()