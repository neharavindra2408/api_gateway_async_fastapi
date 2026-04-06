# Async API Gateway (FastAPI)

## 🚀 Features
- Async API aggregation
- Parallel calls using asyncio
- Redis caching
- Rate limiting
- Circuit breaker
- Fault tolerance

## 🧰 Tech Stack
- FastAPI
- asyncio
- httpx
- Redis
- Docker

## 📊 Architecture
Client → FastAPI → Redis → External APIs

## ▶️ Run Locally
pip install -r requirements.txt
uvicorn app.main:app --reload

## 🐳 Run with Docker
docker-compose up --build

## 🔥 Key Concepts
- Concurrency with asyncio.gather
- Caching with Redis
- Circuit breaker pattern