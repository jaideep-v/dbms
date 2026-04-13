"""Seed script – inserts 10 rows into every table in the flight database."""

import mysql.connector
from passlib.context import CryptContext

pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")

conn = mysql.connector.connect(host="localhost", user="root", password="2007", database="flight")
cur = conn.cursor()

# ── 1. Customers ─────────────────────────────────────────────
customers = [
    ("john_doe",    pwd.hash("pass123"), "John",    "Doe",      "john@email.com",    "9876543210", "123 Main St, New York"),
    ("jane_smith",  pwd.hash("pass123"), "Jane",    "Smith",    "jane@email.com",    "9876543211", "456 Oak Ave, London"),
    ("mike_ross",   pwd.hash("pass123"), "Mike",    "Ross",     "mike@email.com",    "9876543212", "789 Pine Rd, Chicago"),
    ("sara_connor", pwd.hash("pass123"), "Sara",    "Connor",   "sara@email.com",    "9876543213", "321 Elm Blvd, LA"),
    ("alex_wang",   pwd.hash("pass123"), "Alex",    "Wang",     "alex@email.com",    "9876543214", "654 Cedar Ln, Tokyo"),
    ("emma_jones",  pwd.hash("pass123"), "Emma",    "Jones",    "emma@email.com",    "9876543215", "987 Birch Dr, Sydney"),
    ("raj_patel",   pwd.hash("pass123"), "Raj",     "Patel",    "raj@email.com",     "9876543216", "147 Maple St, Mumbai"),
    ("lisa_chen",   pwd.hash("pass123"), "Lisa",    "Chen",     "lisa@email.com",    "9876543217", "258 Walnut Ave, Shanghai"),
    ("tom_brown",   pwd.hash("pass123"), "Tom",     "Brown",    "tom@email.com",     "9876543218", "369 Spruce Ct, Toronto"),
    ("nina_garcia", pwd.hash("pass123"), "Nina",    "Garcia",   "nina@email.com",    "9876543219", "480 Ash Way, Madrid"),
]
cur.executemany(
    "INSERT INTO Customer (username,password,first_name,last_name,email,phone_number,address) VALUES (%s,%s,%s,%s,%s,%s,%s)",
    customers,
)
print("✓ Customers inserted")

# ── 2. Administrators ───────────────────────────────────────
admins = [
    ("admin1",  pwd.hash("admin123")),
    ("admin2",  pwd.hash("admin123")),
    ("admin3",  pwd.hash("admin123")),
    ("admin4",  pwd.hash("admin123")),
    ("admin5",  pwd.hash("admin123")),
    ("admin6",  pwd.hash("admin123")),
    ("admin7",  pwd.hash("admin123")),
    ("admin8",  pwd.hash("admin123")),
    ("admin9",  pwd.hash("admin123")),
    ("admin10", pwd.hash("admin123")),
]
cur.executemany("INSERT INTO Administrator (username,password) VALUES (%s,%s)", admins)
print("✓ Administrators inserted")

# ── 3. Airlines ──────────────────────────────────────────────
airlines = [
    ("Emirates",            None),
    ("Qatar Airways",       None),
    ("Singapore Airlines",  None),
    ("Lufthansa",           None),
    ("British Airways",     None),
    ("Air France",          None),
    ("Delta Airlines",      None),
    ("United Airlines",     None),
    ("IndiGo",              None),
    ("Japan Airlines",      None),
]
cur.executemany("INSERT INTO Airline (airline_name,airline_logo_path) VALUES (%s,%s)", airlines)
print("✓ Airlines inserted")

# ── 4. Flights ───────────────────────────────────────────────
flights = [
    ("EK501",  "2026-03-01 08:00:00", "2026-03-01 14:00:00", "Dubai",     "London",     450.00),
    ("QR302",  "2026-03-02 10:30:00", "2026-03-02 18:30:00", "Doha",      "New York",   780.00),
    ("SQ221",  "2026-03-03 23:00:00", "2026-03-04 06:00:00", "Singapore", "Tokyo",      320.00),
    ("LH440",  "2026-03-05 07:15:00", "2026-03-05 12:15:00", "Frankfurt", "Chicago",    620.00),
    ("BA115",  "2026-03-06 09:00:00", "2026-03-06 11:30:00", "London",    "Paris",      180.00),
    ("AF009",  "2026-03-07 14:00:00", "2026-03-07 16:30:00", "Paris",     "Madrid",     150.00),
    ("DL400",  "2026-03-08 06:00:00", "2026-03-08 10:00:00", "New York",  "LA",         280.00),
    ("UA837",  "2026-03-09 11:00:00", "2026-03-10 14:00:00", "San Francisco","Shanghai",890.00),
    ("6E203",  "2026-03-10 05:30:00", "2026-03-10 08:00:00", "Mumbai",    "Delhi",       90.00),
    ("JL005",  "2026-03-11 17:00:00", "2026-03-11 09:00:00", "Tokyo",     "Sydney",     550.00),
]
cur.executemany(
    "INSERT INTO Flight (flight_number,departure_time,arrival_time,departure,destination,price) VALUES (%s,%s,%s,%s,%s,%s)",
    flights,
)
print("✓ Flights inserted")

# ── 5. Is_Belong_To (each flight → its airline) ─────────────
belong = [
    ("Emirates",           "EK501"),
    ("Qatar Airways",      "QR302"),
    ("Singapore Airlines", "SQ221"),
    ("Lufthansa",          "LH440"),
    ("British Airways",    "BA115"),
    ("Air France",         "AF009"),
    ("Delta Airlines",     "DL400"),
    ("United Airlines",    "UA837"),
    ("IndiGo",             "6E203"),
    ("Japan Airlines",     "JL005"),
]
cur.executemany("INSERT INTO Is_Belong_To (airline_name,flight_number) VALUES (%s,%s)", belong)
print("✓ Is_Belong_To inserted")

# ── 6. Scheduled (admins who scheduled flights) ─────────────
scheduled = [
    ("admin1", "EK501"),
    ("admin2", "QR302"),
    ("admin3", "SQ221"),
    ("admin4", "LH440"),
    ("admin5", "BA115"),
    ("admin6", "AF009"),
    ("admin7", "DL400"),
    ("admin8", "UA837"),
    ("admin9", "6E203"),
    ("admin10","JL005"),
]
cur.executemany("INSERT INTO Scheduled (admin_username,flight_number) VALUES (%s,%s)", scheduled)
print("✓ Scheduled inserted")

# ── 7. Modified (admins who modified airlines) ──────────────
modified = [
    ("admin1",  "Emirates"),
    ("admin2",  "Qatar Airways"),
    ("admin3",  "Singapore Airlines"),
    ("admin4",  "Lufthansa"),
    ("admin5",  "British Airways"),
    ("admin6",  "Air France"),
    ("admin7",  "Delta Airlines"),
    ("admin8",  "United Airlines"),
    ("admin9",  "IndiGo"),
    ("admin10", "Japan Airlines"),
]
cur.executemany("INSERT INTO Modified (admin_username,airline_name) VALUES (%s,%s)", modified)
print("✓ Modified inserted")

# ── 8. Tickets ───────────────────────────────────────────────
for i in range(10):
    status = "Confirmed" if i < 8 else "Cancelled"
    cur.execute("INSERT INTO Ticket (status) VALUES (%s)", (status,))
print("✓ Tickets inserted")

# ── 9. Booked_Flight (ticket → flight) ──────────────────────
booked = [
    (1,  "EK501"),
    (2,  "QR302"),
    (3,  "SQ221"),
    (4,  "LH440"),
    (5,  "BA115"),
    (6,  "AF009"),
    (7,  "DL400"),
    (8,  "UA837"),
    (9,  "6E203"),
    (10, "JL005"),
]
cur.executemany("INSERT INTO Booked_Flight (ticket_id,flight_number) VALUES (%s,%s)", booked)
print("✓ Booked_Flight inserted")

# ── 10. Payment (customer → ticket) ─────────────────────────
payments = [
    ("john_doe",    1),
    ("jane_smith",  2),
    ("mike_ross",   3),
    ("sara_connor", 4),
    ("alex_wang",   5),
    ("emma_jones",  6),
    ("raj_patel",   7),
    ("lisa_chen",   8),
    ("tom_brown",   9),
    ("nina_garcia", 10),
]
cur.executemany("INSERT INTO Payment (customer_username,ticket_id) VALUES (%s,%s)", payments)
print("✓ Payments inserted")

conn.commit()
cur.close()
conn.close()
print("\n✅ All 10 tables seeded with 10 rows each!")
