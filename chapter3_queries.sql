-- ============================================================
-- CHAPTER 3: COMPLEX QUERIES
-- Flight Booking & Management System
-- ============================================================


-- ============================================================
-- 3.1 ADDING CONSTRAINTS AND QUERIES BASED ON CONSTRAINTS
-- ============================================================

-- Question 1: Display flights whose price is greater than 500.
SELECT flight_number, departure, destination, price
FROM Flight
WHERE price > 500;

-- Question 2: Display all confirmed tickets.
SELECT ticket_id, status
FROM Ticket
WHERE status = 'Confirmed';

-- Question 3: Display flights departing from 'Dubai'.
SELECT flight_number, departure_time, arrival_time, destination
FROM Flight
WHERE departure = 'Dubai';


-- ============================================================
-- 3.2 QUERIES BASED ON AGGREGATE FUNCTIONS
-- ============================================================

-- Question 1: Find the total number of flights available.
SELECT COUNT(*) AS total_flights
FROM Flight;

-- Question 2: Find the average price of all flights.
SELECT AVG(price) AS average_price
FROM Flight;

-- Question 3: Find the most expensive flight price.
SELECT MAX(price) AS highest_price
FROM Flight;


-- ============================================================
-- 3.3 COMPLEX QUERIES BASED ON SETS
-- ============================================================

-- Question 1: Display all departure cities and destination cities combined.
SELECT departure AS city FROM Flight
UNION
SELECT destination AS city FROM Flight;

-- Question 2: Find flights that have been booked by at least one customer.
SELECT flight_number
FROM Flight
WHERE flight_number IN
    (SELECT flight_number FROM Booked_Flight);

-- Question 3: Find flights that have NOT been booked by any customer.
SELECT flight_number
FROM Flight
WHERE flight_number NOT IN
    (SELECT flight_number FROM Booked_Flight);


-- ============================================================
-- 3.4 COMPLEX QUERIES BASED ON SUBQUERIES
-- ============================================================

-- Question 1: Find flights whose price is greater than the average price.
SELECT flight_number, departure, destination, price
FROM Flight
WHERE price >
    (SELECT AVG(price) FROM Flight);

-- Question 2: Find customers who have made a payment.
SELECT username, first_name, last_name
FROM Customer
WHERE username IN
    (SELECT customer_username FROM Payment);

-- Question 3: Find flights scheduled by 'admin1'.
SELECT flight_number, departure, destination, departure_time
FROM Flight
WHERE flight_number IN
    (SELECT flight_number FROM Scheduled WHERE admin_username = 'admin1');


-- ============================================================
-- 3.5 COMPLEX QUERIES BASED ON JOINS
-- ============================================================

-- Question 1: Display customer names along with their ticket status.
SELECT c.first_name, c.last_name, t.ticket_id, t.status
FROM Customer c
JOIN Payment p ON c.username = p.customer_username
JOIN Ticket t  ON p.ticket_id = t.ticket_id;

-- Question 2: Display flight details with their airline name.
SELECT f.flight_number, f.departure, f.destination, f.price, i.airline_name
FROM Flight f
JOIN Is_Belong_To i ON f.flight_number = i.flight_number;

-- Question 3: Display customer name along with the flight they booked.
SELECT c.first_name, c.last_name, f.flight_number, f.departure, f.destination
FROM Customer c
JOIN Payment p       ON c.username    = p.customer_username
JOIN Ticket t        ON p.ticket_id   = t.ticket_id
JOIN Booked_Flight b ON t.ticket_id   = b.ticket_id
JOIN Flight f        ON b.flight_number = f.flight_number;


-- ============================================================
-- 3.6 COMPLEX QUERIES BASED ON VIEWS
-- ============================================================

-- Question 1: Create a view to display customer booking details.
CREATE VIEW customer_booking_view AS
SELECT c.first_name, c.last_name, t.ticket_id, t.status, p.payment_date
FROM Customer c
JOIN Payment p ON c.username  = p.customer_username
JOIN Ticket t  ON p.ticket_id = t.ticket_id;

-- Query the view:
SELECT * FROM customer_booking_view;

-- Question 2: Create a view to display flight and airline information.
CREATE VIEW flight_airline_view AS
SELECT f.flight_number, f.departure, f.destination, f.price, i.airline_name
FROM Flight f
JOIN Is_Belong_To i ON f.flight_number = i.flight_number;

-- Query the view:
SELECT * FROM flight_airline_view;

-- Question 3: Create a view to display only confirmed bookings with flight details.
CREATE VIEW confirmed_bookings_view AS
SELECT c.first_name, c.last_name, f.flight_number, f.departure,
       f.destination, f.departure_time, t.status
FROM Customer c
JOIN Payment p       ON c.username      = p.customer_username
JOIN Ticket t        ON p.ticket_id     = t.ticket_id
JOIN Booked_Flight b ON t.ticket_id     = b.ticket_id
JOIN Flight f        ON b.flight_number = f.flight_number
WHERE t.status = 'Confirmed';

-- Query the view:
SELECT * FROM confirmed_bookings_view;


-- ============================================================
-- 3.7 COMPLEX QUERIES BASED ON TRIGGERS
-- ============================================================

-- Supporting table for Trigger 3 (run this first):
CREATE TABLE IF NOT EXISTS Flight_Price_Log (
    log_id        INT AUTO_INCREMENT PRIMARY KEY,
    flight_number VARCHAR(20),
    old_price     DECIMAL(10,2),
    new_price     DECIMAL(10,2),
    changed_at    DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Question 1: Prevent booking a cancelled ticket (BEFORE INSERT on Payment).
DELIMITER $$
CREATE TRIGGER prevent_cancelled_ticket_payment
BEFORE INSERT ON Payment
FOR EACH ROW
BEGIN
    DECLARE ticket_status VARCHAR(50);
    SELECT status INTO ticket_status
    FROM Ticket
    WHERE ticket_id = NEW.ticket_id;

    IF ticket_status = 'Cancelled' THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Cannot make payment for a cancelled ticket';
    END IF;
END $$
DELIMITER ;

-- Test: Try to insert a payment for ticket_id 9 (status = 'Cancelled')
-- INSERT INTO Payment (customer_username, ticket_id) VALUES ('john_doe', 9);
-- Expected output: ERROR 1644 (45000): Cannot make payment for a cancelled ticket

-- Question 2: Prevent inserting a flight with a negative price.
DELIMITER $$
CREATE TRIGGER check_flight_price
BEFORE INSERT ON Flight
FOR EACH ROW
BEGIN
    IF NEW.price < 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Flight price cannot be negative';
    END IF;
END $$
DELIMITER ;

-- Test: Try to insert a flight with negative price
-- INSERT INTO Flight VALUES ('XX999','2026-04-01 10:00:00','2026-04-01 12:00:00','Chennai','Kolkata',-100.00);
-- Expected output: ERROR 1644 (45000): Flight price cannot be negative

-- Question 3: Automatically log price changes whenever a flight price is updated.
DELIMITER $$
CREATE TRIGGER log_flight_price_change
AFTER UPDATE ON Flight
FOR EACH ROW
BEGIN
    IF OLD.price <> NEW.price THEN
        INSERT INTO Flight_Price_Log (flight_number, old_price, new_price)
        VALUES (OLD.flight_number, OLD.price, NEW.price);
    END IF;
END $$
DELIMITER ;

-- Test: Update the price of flight EK501
UPDATE Flight SET price = 500.00 WHERE flight_number = 'EK501';
SELECT * FROM Flight_Price_Log;


-- ============================================================
-- 3.8 COMPLEX QUERIES BASED ON CURSORS
-- ============================================================

-- Question 1: Display all flight numbers and their routes using a cursor.
DELIMITER $$
CREATE PROCEDURE show_flights_cursor()
BEGIN
    DECLARE done      INT DEFAULT 0;
    DECLARE fnum      VARCHAR(20);
    DECLARE fdep      VARCHAR(100);
    DECLARE fdest     VARCHAR(100);

    DECLARE flight_cursor CURSOR FOR
        SELECT flight_number, departure, destination FROM Flight;

    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = 1;

    OPEN flight_cursor;

    read_loop: LOOP
        FETCH flight_cursor INTO fnum, fdep, fdest;
        IF done THEN
            LEAVE read_loop;
        END IF;
        SELECT fnum AS flight_number, fdep AS departure, fdest AS destination;
    END LOOP;

    CLOSE flight_cursor;
END $$
DELIMITER ;

-- Query:
CALL show_flights_cursor();

-- Question 2: Display all customer first names and last names using a cursor.
DELIMITER $$
CREATE PROCEDURE show_customers_cursor()
BEGIN
    DECLARE done  INT DEFAULT 0;
    DECLARE fname VARCHAR(50);
    DECLARE lname VARCHAR(50);

    DECLARE customer_cursor CURSOR FOR
        SELECT first_name, last_name FROM Customer;

    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = 1;

    OPEN customer_cursor;

    read_loop: LOOP
        FETCH customer_cursor INTO fname, lname;
        IF done THEN
            LEAVE read_loop;
        END IF;
        SELECT fname AS first_name, lname AS last_name;
    END LOOP;

    CLOSE customer_cursor;
END $$
DELIMITER ;

-- Query:
CALL show_customers_cursor();

-- Question 3: Display flight number and price for all flights using a cursor.
DELIMITER $$
CREATE PROCEDURE show_flight_prices_cursor()
BEGIN
    DECLARE done  INT DEFAULT 0;
    DECLARE fnum  VARCHAR(20);
    DECLARE fprice DECIMAL(10,2);

    DECLARE price_cursor CURSOR FOR
        SELECT flight_number, price FROM Flight;

    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = 1;

    OPEN price_cursor;

    read_loop: LOOP
        FETCH price_cursor INTO fnum, fprice;
        IF done THEN
            LEAVE read_loop;
        END IF;
        SELECT fnum AS flight_number, fprice AS price;
    END LOOP;

    CLOSE price_cursor;
END $$
DELIMITER ;

-- Query:
CALL show_flight_prices_cursor();
