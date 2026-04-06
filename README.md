# Async API Gateway (FastAPI)

## 📌 Overview
This project is a production-style async API Gateway built using FastAPI. It aggregates data from multiple third-party APIs (weather, news, stocks) and returns a unified response.

## 🚀 Features
- Async API calls using `asyncio.gather`
- Aggregation of multiple external APIs
- Redis caching with TTL
- Rate limiting using Redis
- Circuit breaker for fault tolerance
- JWT-based authentication
- Dockerized deployment

## 🧰 Tech Stack
- FastAPI
- Python (asyncio, httpx)
- Redis
- Docker & Docker Compose
- JWT Authentication (OAuth2)

---

## 🧠 Architecture
Client → FastAPI → Redis → External APIs

---

## ▶️ Run Locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload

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