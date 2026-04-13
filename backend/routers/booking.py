from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from datetime import datetime
from decimal import Decimal

from backend.database import get_db

router = APIRouter()


class BookingRequest(BaseModel):
    customer_username: str
    flight_number: str


@router.post("/book")
def book_flight(data: BookingRequest, db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    # Verify customer
    cur.execute("SELECT username FROM Customer WHERE username=%s", (data.customer_username,))
    if not cur.fetchone():
        raise HTTPException(404, "Customer not found")
    # Verify flight
    cur.execute("SELECT * FROM Flight WHERE flight_number=%s", (data.flight_number,))
    if not cur.fetchone():
        raise HTTPException(404, "Flight not found")
    # Create ticket
    cur.execute("INSERT INTO Ticket (status) VALUES ('Confirmed')")
    ticket_id = cur.lastrowid
    # Link ticket to flight
    cur.execute(
        "INSERT INTO Booked_Flight (ticket_id, flight_number) VALUES (%s,%s)",
        (ticket_id, data.flight_number),
    )
    # Create payment record
    cur.execute(
        "INSERT INTO Payment (customer_username, ticket_id) VALUES (%s,%s)",
        (data.customer_username, ticket_id),
    )
    db.commit()
    return {"message": "Flight booked successfully", "ticket_id": ticket_id}


@router.get("/my-bookings")
def my_bookings(customer_username: str = Query(...), db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    cur.execute(
        """SELECT t.ticket_id, t.status, f.flight_number, f.departure, f.destination,
                  f.departure_time, f.arrival_time, f.price, p.payment_date,
                  ibt.airline_name
           FROM Payment p
           JOIN Ticket t ON p.ticket_id = t.ticket_id
           JOIN Booked_Flight bf ON t.ticket_id = bf.ticket_id
           JOIN Flight f ON bf.flight_number = f.flight_number
           LEFT JOIN Is_Belong_To ibt ON f.flight_number = ibt.flight_number
           WHERE p.customer_username = %s
           ORDER BY p.payment_date DESC""",
        (customer_username,),
    )
    bookings = cur.fetchall()
    for b in bookings:
        for k, v in b.items():
            if isinstance(v, datetime):
                b[k] = v.strftime("%Y-%m-%d %H:%M:%S")
            elif isinstance(v, Decimal):
                b[k] = float(v)
    return bookings


@router.put("/cancel/{ticket_id}")
def cancel_booking(ticket_id: int, customer_username: str = Query(...), db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    # Verify ownership
    cur.execute(
        "SELECT * FROM Payment WHERE ticket_id=%s AND customer_username=%s",
        (ticket_id, customer_username),
    )
    if not cur.fetchone():
        raise HTTPException(403, "Booking not found or not yours")
    cur.execute("UPDATE Ticket SET status='Cancelled' WHERE ticket_id=%s", (ticket_id,))
    db.commit()
    return {"message": "Booking cancelled successfully"}
