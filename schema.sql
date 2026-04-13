-- Entities

CREATE TABLE Customer (
    username VARCHAR(50) PRIMARY KEY,
    password VARCHAR(255) NOT NULL,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    email VARCHAR(100),
    phone_number VARCHAR(20),
    address TEXT
);

CREATE TABLE Administrator (
    username VARCHAR(50) PRIMARY KEY,
    password VARCHAR(255) NOT NULL
);

CREATE TABLE Airline ( 
    airline_name VARCHAR(100) PRIMARY KEY,
    airline_logo_path VARCHAR(255)
);

CREATE TABLE Flight (
    flight_number VARCHAR(20) PRIMARY KEY,
    departure_time DATETIME,
    arrival_time DATETIME,
    departure VARCHAR(100),
    destination VARCHAR(100),
    price DECIMAL(10, 2)
);

-- "ticket_status" in the diagram serves as the Ticket entity
CREATE TABLE Ticket (
    ticket_id INT AUTO_INCREMENT PRIMARY KEY,
    status VARCHAR(50)
);

-- Relationships (Modeled as Junction Tables due to N:N notation)

-- Relationship: Payment (Customer <-> Ticket)
CREATE TABLE Payment (
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_username VARCHAR(50),
    ticket_id INT,
    payment_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_username) REFERENCES Customer(username) ON DELETE CASCADE,
    FOREIGN KEY (ticket_id) REFERENCES Ticket(ticket_id) ON DELETE CASCADE
);

-- Relationship: Booked_flight (Ticket <-> Flight)
CREATE TABLE Booked_Flight (
    ticket_id INT,
    flight_number VARCHAR(20),
    PRIMARY KEY (ticket_id, flight_number),
    FOREIGN KEY (ticket_id) REFERENCES Ticket(ticket_id) ON DELETE CASCADE,
    FOREIGN KEY (flight_number) REFERENCES Flight(flight_number) ON DELETE CASCADE
);

-- Relationship: Modified (Administrator <-> Airline)
CREATE TABLE Modified (
    admin_username VARCHAR(50),
    airline_name VARCHAR(100),
    modification_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (admin_username, airline_name),
    FOREIGN KEY (admin_username) REFERENCES Administrator(username) ON DELETE CASCADE,
    FOREIGN KEY (airline_name) REFERENCES Airline(airline_name) ON DELETE CASCADE
);

-- Relationship: Scheduled (Administrator <-> Flight)
CREATE TABLE Scheduled (
    admin_username VARCHAR(50),
    flight_number VARCHAR(20),
    schedule_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (admin_username, flight_number),
    FOREIGN KEY (admin_username) REFERENCES Administrator(username) ON DELETE CASCADE,
    FOREIGN KEY (flight_number) REFERENCES Flight(flight_number) ON DELETE CASCADE
);

-- Relationship: Is_Belong_to (Airline <-> Flight)
CREATE TABLE Is_Belong_To (
    airline_name VARCHAR(100),
    flight_number VARCHAR(20),
    PRIMARY KEY (airline_name, flight_number),
    FOREIGN KEY (airline_name) REFERENCES Airline(airline_name) ON DELETE CASCADE,
    FOREIGN KEY (flight_number) REFERENCES Flight(flight_number) ON DELETE CASCADE
);
