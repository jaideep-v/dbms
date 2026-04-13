from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

from backend.database import get_db

router = APIRouter()


class FlightCreate(BaseModel):
    flight_number: str
    departure_time: str
    arrival_time: str
    departure: str
    destination: str
    price: float
    airline_name: str


class FlightUpdate(BaseModel):
    departure_time: Optional[str] = None
    arrival_time: Optional[str] = None
    departure: Optional[str] = None
    destination: Optional[str] = None
    price: Optional[float] = None


# ── List / Search Flights ────────────────────────────────────────────────────

@router.get("/")
def list_flights(
    departure: Optional[str] = None,
    destination: Optional[str] = None,
    date: Optional[str] = None,
    db=Depends(get_db),
):
    cur = db.cursor(dictionary=True)
    query = """
        SELECT f.*, ibt.airline_name
        FROM Flight f
        LEFT JOIN Is_Belong_To ibt ON f.flight_number = ibt.flight_number
        WHERE 1=1
    """
    params = []
    if departure:
        query += " AND f.departure LIKE %s"
        params.append(f"%{departure}%")
    if destination:
        query += " AND f.destination LIKE %s"
        params.append(f"%{destination}%")
    if date:
        query += " AND DATE(f.departure_time) = %s"
        params.append(date)
    query += " ORDER BY f.departure_time"
    cur.execute(query, params)
    flights = cur.fetchall()
    # Convert datetime objects to strings
    for f in flights:
        for k, v in f.items():
            if isinstance(v, datetime):
                f[k] = v.strftime("%Y-%m-%d %H:%M:%S")
    return flights


@router.get("/{flight_number}")
def get_flight(flight_number: str, db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    cur.execute(
        """SELECT f.*, ibt.airline_name
           FROM Flight f
           LEFT JOIN Is_Belong_To ibt ON f.flight_number = ibt.flight_number
           WHERE f.flight_number=%s""",
        (flight_number,),
    )
    flight = cur.fetchone()
    if not flight:
        raise HTTPException(404, "Flight not found")
    for k, v in flight.items():
        if isinstance(v, datetime):
            flight[k] = v.strftime("%Y-%m-%d %H:%M:%S")
    return flight


# ── Create Flight (Admin) ───────────────────────────────────────────────────

@router.post("/")
def create_flight(data: FlightCreate, admin_username: str = Query(...), db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    # Check airline exists
    cur.execute("SELECT airline_name FROM Airline WHERE airline_name=%s", (data.airline_name,))
    if not cur.fetchone():
        raise HTTPException(400, "Airline does not exist")
    # Insert flight
    cur.execute(
        """INSERT INTO Flight (flight_number, departure_time, arrival_time, departure, destination, price)
           VALUES (%s,%s,%s,%s,%s,%s)""",
        (data.flight_number, data.departure_time, data.arrival_time,
         data.departure, data.destination, data.price),
    )
    # Link to airline
    cur.execute(
        "INSERT INTO Is_Belong_To (airline_name, flight_number) VALUES (%s,%s)",
        (data.airline_name, data.flight_number),
    )
    # Record who scheduled it
    cur.execute(
        "INSERT INTO Scheduled (admin_username, flight_number) VALUES (%s,%s)",
        (admin_username, data.flight_number),
    )
    db.commit()
    return {"message": "Flight created successfully"}


# ── Update Flight (Admin) ───────────────────────────────────────────────────

@router.put("/{flight_number}")
def update_flight(flight_number: str, data: FlightUpdate, admin_username: str = Query(...), db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM Flight WHERE flight_number=%s", (flight_number,))
    if not cur.fetchone():
        raise HTTPException(404, "Flight not found")
    updates = []
    params = []
    for field, value in data.dict(exclude_none=True).items():
        updates.append(f"{field}=%s")
        params.append(value)
    if not updates:
        raise HTTPException(400, "Nothing to update")
    params.append(flight_number)
    cur.execute(f"UPDATE Flight SET {', '.join(updates)} WHERE flight_number=%s", params)
    # Update scheduled record
    cur.execute(
        """INSERT INTO Scheduled (admin_username, flight_number) VALUES (%s,%s)
           ON DUPLICATE KEY UPDATE schedule_time=CURRENT_TIMESTAMP""",
        (admin_username, flight_number),
    )
    db.commit()
    return {"message": "Flight updated successfully"}


# ── Delete Flight (Admin) ───────────────────────────────────────────────────

@router.delete("/{flight_number}")
def delete_flight(flight_number: str, admin_username: str = Query(...), db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM Flight WHERE flight_number=%s", (flight_number,))
    if not cur.fetchone():
        raise HTTPException(404, "Flight not found")
    cur.execute("DELETE FROM Flight WHERE flight_number=%s", (flight_number,))
    db.commit()
    return {"message": "Flight deleted successfully"}
