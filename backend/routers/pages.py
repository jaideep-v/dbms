from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
import os

router = APIRouter()

TEMPLATE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "frontend", "templates")
templates = Jinja2Templates(directory=TEMPLATE_DIR)


@router.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@router.get("/login")
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})


@router.get("/register")
def register_page(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})


@router.get("/dashboard")
def customer_dashboard(request: Request):
    return templates.TemplateResponse("customer_dashboard.html", {"request": request})


@router.get("/admin-login")
def admin_login_page(request: Request):
    return templates.TemplateResponse("admin_login.html", {"request": request})


@router.get("/admin-panel")
def admin_panel(request: Request):
    return templates.TemplateResponse("admin_panel.html", {"request": request})


@router.get("/search-flights")
def search_flights_page(request: Request):
    return templates.TemplateResponse("search_flights.html", {"request": request})


@router.get("/my-bookings")
def my_bookings_page(request: Request):
    return templates.TemplateResponse("my_bookings.html", {"request": request})
