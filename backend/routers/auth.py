from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from passlib.context import CryptContext

from backend.database import get_db

router = APIRouter()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# ── Schemas ──────────────────────────────────────────────────────────────────

class CustomerRegister(BaseModel):
    username: str
    password: str
    first_name: str
    last_name: str
    email: str
    phone_number: str
    address: str


class AdminRegister(BaseModel):
    username: str
    password: str


class LoginRequest(BaseModel):
    username: str
    password: str


# ── Customer Auth ────────────────────────────────────────────────────────────

@router.post("/customer/register")
def register_customer(data: CustomerRegister, db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT username FROM Customer WHERE username=%s", (data.username,))
    if cur.fetchone():
        raise HTTPException(400, "Username already exists")
    hashed = pwd_context.hash(data.password)
    cur.execute(
        """INSERT INTO Customer (username, password, first_name, last_name, email, phone_number, address)
           VALUES (%s,%s,%s,%s,%s,%s,%s)""",
        (data.username, hashed, data.first_name, data.last_name,
         data.email, data.phone_number, data.address),
    )
    db.commit()
    return {"message": "Customer registered successfully"}


@router.post("/customer/login")
def login_customer(data: LoginRequest, db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM Customer WHERE username=%s", (data.username,))
    user = cur.fetchone()
    if not user or not pwd_context.verify(data.password, user["password"]):
        raise HTTPException(401, "Invalid credentials")
    return {
        "message": "Login successful",
        "user": {
            "username": user["username"],
            "first_name": user["first_name"],
            "last_name": user["last_name"],
            "email": user["email"],
            "phone_number": user["phone_number"],
            "address": user["address"],
        },
    }


# ── Admin Auth ───────────────────────────────────────────────────────────────

@router.post("/admin/register")
def register_admin(data: AdminRegister, db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT username FROM Administrator WHERE username=%s", (data.username,))
    if cur.fetchone():
        raise HTTPException(400, "Admin username already exists")
    hashed = pwd_context.hash(data.password)
    cur.execute(
        "INSERT INTO Administrator (username, password) VALUES (%s,%s)",
        (data.username, hashed),
    )
    db.commit()
    return {"message": "Admin registered successfully"}


@router.post("/admin/login")
def login_admin(data: LoginRequest, db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM Administrator WHERE username=%s", (data.username,))
    user = cur.fetchone()
    if not user or not pwd_context.verify(data.password, user["password"]):
        raise HTTPException(401, "Invalid credentials")
    return {"message": "Login successful", "user": {"username": user["username"]}}
