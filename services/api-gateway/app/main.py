from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import httpx
import os
from typing import Optional

app = FastAPI(title="Driver Training API Gateway", version="1.0.0")

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Service URLs
USER_SERVICE_URL = os.getenv("USER_SERVICE_URL", "http://user-service:8001")
COURSE_SERVICE_URL = os.getenv("COURSE_SERVICE_URL", "http://course-service:8002")
BOOKING_SERVICE_URL = os.getenv("BOOKING_SERVICE_URL", "http://booking-service:8003")
CHATBOT_SERVICE_URL = os.getenv("CHATBOT_SERVICE_URL", "http://chatbot-service:8004")

@app.get("/")
async def root():
    return {
        "message": "Driver Training School API Gateway",
        "version": "1.0.0",
        "services": {
            "users": "/api/users",
            "courses": "/api/courses",
            "bookings": "/api/bookings",
            "chatbot": "/api/chatbot"
        }
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "api-gateway"}

# User Service Routes
@app.api_route("/api/users/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def proxy_users(path: str, request):
    async with httpx.AsyncClient() as client:
        try:
            response = await client.request(
                method=request.method,
                url=f"{USER_SERVICE_URL}/{path}",
                headers=dict(request.headers),
                content=await request.body()
            )
            return response.json()
        except httpx.RequestError as e:
            raise HTTPException(status_code=503, detail=f"User service unavailable: {str(e)}")

# Course Service Routes
@app.api_route("/api/courses/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def proxy_courses(path: str, request):
    async with httpx.AsyncClient() as client:
        try:
            response = await client.request(
                method=request.method,
                url=f"{COURSE_SERVICE_URL}/{path}",
                headers=dict(request.headers),
                content=await request.body()
            )
            return response.json()
        except httpx.RequestError as e:
            raise HTTPException(status_code=503, detail=f"Course service unavailable: {str(e)}")

# Booking Service Routes
@app.api_route("/api/bookings/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def proxy_bookings(path: str, request):
    async with httpx.AsyncClient() as client:
        try:
            response = await client.request(
                method=request.method,
                url=f"{BOOKING_SERVICE_URL}/{path}",
                headers=dict(request.headers),
                content=await request.body()
            )
            return response.json()
        except httpx.RequestError as e:
            raise HTTPException(status_code=503, detail=f"Booking service unavailable: {str(e)}")

# Chatbot Service Routes
@app.api_route("/api/chatbot/{path:path}", methods=["GET", "POST"])
async def proxy_chatbot(path: str, request):
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.request(
                method=request.method,
                url=f"{CHATBOT_SERVICE_URL}/{path}",
                headers=dict(request.headers),
                content=await request.body()
            )
            return response.json()
        except httpx.RequestError as e:
            raise HTTPException(status_code=503, detail=f"Chatbot service unavailable: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
