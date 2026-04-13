from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
import os

from backend.routers import auth, flights, admin, airlines, booking, pages

app = FastAPI(title="Flight Booking System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static files
STATIC_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend", "static")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

# Routers – API
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(flights.router, prefix="/api/flights", tags=["Flights"])
app.include_router(admin.router, prefix="/api/admin", tags=["Admin"])
app.include_router(airlines.router, prefix="/api/airlines", tags=["Airlines"])
app.include_router(booking.router, prefix="/api/booking", tags=["Booking"])

# Routers – Pages
app.include_router(pages.router, tags=["Pages"])
