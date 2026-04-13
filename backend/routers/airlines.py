from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

from backend.database import get_db

router = APIRouter()


class AirlineCreate(BaseModel):
    airline_name: str
    airline_logo_path: Optional[str] = None


class AirlineUpdate(BaseModel):
    airline_logo_path: Optional[str] = None


@router.get("/")
def list_airlines(db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM Airline ORDER BY airline_name")
    return cur.fetchall()


@router.get("/{airline_name}")
def get_airline(airline_name: str, db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM Airline WHERE airline_name=%s", (airline_name,))
    airline = cur.fetchone()
    if not airline:
        raise HTTPException(404, "Airline not found")
    return airline


@router.get("/{airline_name}/flights")
def get_airline_flights(airline_name: str, db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    cur.execute(
        """SELECT f.* FROM Flight f
           JOIN Is_Belong_To ibt ON f.flight_number = ibt.flight_number
           WHERE ibt.airline_name=%s
           ORDER BY f.departure_time""",
        (airline_name,),
    )
    flights = cur.fetchall()
    for f in flights:
        for k, v in f.items():
            if isinstance(v, datetime):
                f[k] = v.strftime("%Y-%m-%d %H:%M:%S")
    return flights


@router.post("/")
def create_airline(data: AirlineCreate, admin_username: str = Query(...), db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT airline_name FROM Airline WHERE airline_name=%s", (data.airline_name,))
    if cur.fetchone():
        raise HTTPException(400, "Airline already exists")
    cur.execute(
        "INSERT INTO Airline (airline_name, airline_logo_path) VALUES (%s,%s)",
        (data.airline_name, data.airline_logo_path),
    )
    # Record the modification
    cur.execute(
        "INSERT INTO Modified (admin_username, airline_name) VALUES (%s,%s)",
        (admin_username, data.airline_name),
    )
    db.commit()
    return {"message": "Airline created successfully"}


@router.put("/{airline_name}")
def update_airline(airline_name: str, data: AirlineUpdate, admin_username: str = Query(...), db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM Airline WHERE airline_name=%s", (airline_name,))
    if not cur.fetchone():
        raise HTTPException(404, "Airline not found")
    if data.airline_logo_path is not None:
        cur.execute("UPDATE Airline SET airline_logo_path=%s WHERE airline_name=%s",
                     (data.airline_logo_path, airline_name))
    # Record modification
    cur.execute(
        """INSERT INTO Modified (admin_username, airline_name) VALUES (%s,%s)
           ON DUPLICATE KEY UPDATE modification_time=CURRENT_TIMESTAMP""",
        (admin_username, airline_name),
    )
    db.commit()
    return {"message": "Airline updated successfully"}


@router.delete("/{airline_name}")
def delete_airline(airline_name: str, admin_username: str = Query(...), db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM Airline WHERE airline_name=%s", (airline_name,))
    if not cur.fetchone():
        raise HTTPException(404, "Airline not found")
    cur.execute("DELETE FROM Airline WHERE airline_name=%s", (airline_name,))
    db.commit()
    return {"message": "Airline deleted successfully"}
