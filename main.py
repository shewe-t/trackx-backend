from fastapi import FastAPI, Request, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

from routes import admin
from routes import auth
from routes import cases
from routes.notifications import router as notifications_router

# Load environment variables from .env
load_dotenv()

# Create FastAPI instance
app = FastAPI()

# Setup CORS to allow frontend to access backend
raw_origins = os.getenv("ALLOWED_ORIGINS", "")
origins = [origin.strip() for origin in raw_origins.split(",") if origin.strip()]

# If no origins specified or wildcard, allow all
if not origins or "*" in origins:
    origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173", 
        "https://trackx-frontend.vercel.app",  # Remove the trailing slash
        "https://*.vercel.app"  # Remove the trailing comma
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount routers
app.include_router(auth.router, prefix="/auth")
app.include_router(cases.router)
app.include_router(admin.admin_router)
app.include_router(notifications_router, prefix="/notifications")

# Routes
@app.get("/ping")
def ping():
    return {"message": "pong"}

@app.get("/")
def read_root():
    return {"status": "TrackX Backend is running"}