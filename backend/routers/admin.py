from fastapi import APIRouter, Depends, HTTPException
from datetime import datetime
from decimal import Decimal

from backend.database import get_db

router = APIRouter()


@router.get("/dashboard")
def admin_dashboard(db=Depends(get_db)):
    cur = db.cursor(dictionary=True)

    cur.execute("SELECT COUNT(*) as count FROM Customer")
    customers = cur.fetchone()["count"]

    cur.execute("SELECT COUNT(*) as count FROM Flight")
    flights = cur.fetchone()["count"]

    cur.execute("SELECT COUNT(*) as count FROM Airline")
    airlines = cur.fetchone()["count"]

    cur.execute("SELECT COUNT(*) as count FROM Ticket")
    tickets = cur.fetchone()["count"]

    cur.execute("SELECT COUNT(*) as count FROM Ticket WHERE status='Confirmed'")
    active_bookings = cur.fetchone()["count"]

    cur.execute("SELECT COUNT(*) as count FROM Ticket WHERE status='Cancelled'")
    cancelled = cur.fetchone()["count"]

    return {
        "total_customers": customers,
        "total_flights": flights,
        "total_airlines": airlines,
        "total_tickets": tickets,
        "active_bookings": active_bookings,
        "cancelled_bookings": cancelled,
    }


@router.get("/customers")
def list_customers(db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT username, first_name, last_name, email, phone_number, address FROM Customer ORDER BY username")
    return cur.fetchall()


@router.get("/bookings")
def list_all_bookings(db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    cur.execute(
        """SELECT t.ticket_id, t.status, f.flight_number, f.departure, f.destination,
                  f.departure_time, f.arrival_time, f.price,
                  p.customer_username, p.payment_date, ibt.airline_name
           FROM Payment p
           JOIN Ticket t ON p.ticket_id = t.ticket_id
           JOIN Booked_Flight bf ON t.ticket_id = bf.ticket_id
           JOIN Flight f ON bf.flight_number = f.flight_number
           LEFT JOIN Is_Belong_To ibt ON f.flight_number = ibt.flight_number
           ORDER BY p.payment_date DESC"""
    )
    bookings = cur.fetchall()
    for b in bookings:
        for k, v in b.items():
            if isinstance(v, datetime):
                b[k] = v.strftime("%Y-%m-%d %H:%M:%S")
            elif isinstance(v, Decimal):
                b[k] = float(v)
    return bookings


@router.get("/scheduled")
def list_scheduled(db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    cur.execute(
        """SELECT s.admin_username, s.flight_number, s.schedule_time,
                  f.departure, f.destination, f.departure_time, f.arrival_time
           FROM Scheduled s
           JOIN Flight f ON s.flight_number = f.flight_number
           ORDER BY s.schedule_time DESC"""
    )
    rows = cur.fetchall()
    for r in rows:
        for k, v in r.items():
            if isinstance(v, datetime):
                r[k] = v.strftime("%Y-%m-%d %H:%M:%S")
    return rows


@router.get("/modifications")
def list_modifications(db=Depends(get_db)):
    cur = db.cursor(dictionary=True)
    cur.execute(
        """SELECT m.admin_username, m.airline_name, m.modification_time
           FROM Modified m
           ORDER BY m.modification_time DESC"""
    )
    rows = cur.fetchall()
    for r in rows:
        for k, v in r.items():
            if isinstance(v, datetime):
                r[k] = v.strftime("%Y-%m-%d %H:%M:%S")
    return rows
