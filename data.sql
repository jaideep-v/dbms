-- ============================================================
-- Sample Data: 10 rows per table
-- Run after schema.sql
-- ============================================================

-- 1. Customer
INSERT INTO Customer (username, password, first_name, last_name, email, phone_number, address) VALUES
('alice',    'hashed_pw_1', 'Alice',   'Smith',    'alice@email.com',    '555-0101', '10 Maple St, NY'),
('bob',      'hashed_pw_2', 'Bob',     'Johnson',  'bob@email.com',      '555-0102', '22 Oak Ave, CA'),
('carol',    'hashed_pw_3', 'Carol',   'Williams', 'carol@email.com',    '555-0103', '33 Pine Rd, TX'),
('dave',     'hashed_pw_4', 'Dave',    'Brown',    'dave@email.com',     '555-0104', '44 Elm Blvd, FL'),
('eve',      'hashed_pw_5', 'Eve',     'Jones',    'eve@email.com',      '555-0105', '55 Cedar Ln, WA'),
('frank',    'hashed_pw_6', 'Frank',   'Garcia',   'frank@email.com',    '555-0106', '66 Birch Dr, IL'),
('grace',    'hashed_pw_7', 'Grace',   'Martinez', 'grace@email.com',    '555-0107', '77 Walnut Ct, OH'),
('henry',    'hashed_pw_8', 'Henry',   'Davis',    'henry@email.com',    '555-0108', '88 Spruce Way, CO'),
('iris',     'hashed_pw_9', 'Iris',    'Wilson',   'iris@email.com',     '555-0109', '99 Ash Pl, AZ'),
('jack',     'hashed_pw_10','Jack',    'Taylor',   'jack@email.com',     '555-0110', '100 Poplar St, GA');

-- 2. Administrator
INSERT INTO Administrator (username, password) VALUES
('admin1',  'admin_pw_1'),
('admin2',  'admin_pw_2'),
('admin3',  'admin_pw_3'),
('admin4',  'admin_pw_4'),
('admin5',  'admin_pw_5'),
('admin6',  'admin_pw_6'),
('admin7',  'admin_pw_7'),
('admin8',  'admin_pw_8'),
('admin9',  'admin_pw_9'),
('admin10', 'admin_pw_10');

-- 3. Airline
INSERT INTO Airline (airline_name, airline_logo_path) VALUES
('SkyWings',      '/logos/skywings.png'),
('AirNova',       '/logos/airnova.png'),
('BlueSky',       '/logos/bluesky.png'),
('StarAir',       '/logos/starair.png'),
('PacificJet',    '/logos/pacificjet.png'),
('AtlantaFly',    '/logos/atlantafly.png'),
('Sunrise Air',   '/logos/sunriseair.png'),
('PolarRoute',    '/logos/polarroute.png'),
('CoastalWings',  '/logos/coastalwings.png'),
('MountainAir',   '/logos/mountainair.png');

-- 4. Flight
INSERT INTO Flight (flight_number, departure_time, arrival_time, departure, destination, price) VALUES
('FL001', '2026-04-01 08:00:00', '2026-04-01 11:30:00', 'New York',      'Los Angeles',  299.99),
('FL002', '2026-04-02 09:00:00', '2026-04-02 12:00:00', 'Chicago',       'Miami',        199.50),
('FL003', '2026-04-03 07:00:00', '2026-04-03 10:45:00', 'Houston',       'Seattle',      349.00),
('FL004', '2026-04-04 13:00:00', '2026-04-04 16:00:00', 'Phoenix',       'Denver',       159.99),
('FL005', '2026-04-05 06:00:00', '2026-04-05 09:30:00', 'San Francisco', 'Dallas',       279.00),
('FL006', '2026-04-06 14:00:00', '2026-04-06 18:15:00', 'Atlanta',       'Boston',       219.99),
('FL007', '2026-04-07 10:00:00', '2026-04-07 13:00:00', 'Las Vegas',     'Orlando',      189.00),
('FL008', '2026-04-08 16:00:00', '2026-04-08 20:30:00', 'Seattle',       'New York',     399.00),
('FL009', '2026-04-09 05:30:00', '2026-04-09 08:00:00', 'Denver',        'Chicago',      149.99),
('FL010', '2026-04-10 11:00:00', '2026-04-10 14:45:00', 'Boston',        'San Francisco',329.00);

-- 5. Ticket (AUTO_INCREMENT; IDs will be 1–10)
INSERT INTO Ticket (status) VALUES
('Confirmed'),
('Confirmed'),
('Pending'),
('Confirmed'),
('Cancelled'),
('Confirmed'),
('Pending'),
('Confirmed'),
('Confirmed'),
('Cancelled');

-- 6. Payment (references Customer + Ticket)
INSERT INTO Payment (customer_username, ticket_id, payment_date) VALUES
('alice',  1, '2026-03-01 10:00:00'),
('bob',    2, '2026-03-02 11:00:00'),
('carol',  3, '2026-03-03 12:00:00'),
('dave',   4, '2026-03-04 13:00:00'),
('eve',    5, '2026-03-05 14:00:00'),
('frank',  6, '2026-03-06 15:00:00'),
('grace',  7, '2026-03-07 16:00:00'),
('henry',  8, '2026-03-08 17:00:00'),
('iris',   9, '2026-03-09 18:00:00'),
('jack',  10, '2026-03-10 19:00:00');

-- 7. Booked_Flight (references Ticket + Flight)
INSERT INTO Booked_Flight (ticket_id, flight_number) VALUES
(1,  'FL001'),
(2,  'FL002'),
(3,  'FL003'),
(4,  'FL004'),
(5,  'FL005'),
(6,  'FL006'),
(7,  'FL007'),
(8,  'FL008'),
(9,  'FL009'),
(10, 'FL010');

-- 8. Modified (references Administrator + Airline)
INSERT INTO Modified (admin_username, airline_name, modification_time) VALUES
('admin1',  'SkyWings',     '2026-03-01 08:00:00'),
('admin2',  'AirNova',      '2026-03-02 08:00:00'),
('admin3',  'BlueSky',      '2026-03-03 08:00:00'),
('admin4',  'StarAir',      '2026-03-04 08:00:00'),
('admin5',  'PacificJet',   '2026-03-05 08:00:00'),
('admin6',  'AtlantaFly',   '2026-03-06 08:00:00'),
('admin7',  'Sunrise Air',  '2026-03-07 08:00:00'),
('admin8',  'PolarRoute',   '2026-03-08 08:00:00'),
('admin9',  'CoastalWings', '2026-03-09 08:00:00'),
('admin10', 'MountainAir',  '2026-03-10 08:00:00');

-- 9. Scheduled (references Administrator + Flight)
INSERT INTO Scheduled (admin_username, flight_number, schedule_time) VALUES
('admin1',  'FL001', '2026-02-01 09:00:00'),
('admin2',  'FL002', '2026-02-02 09:00:00'),
('admin3',  'FL003', '2026-02-03 09:00:00'),
('admin4',  'FL004', '2026-02-04 09:00:00'),
('admin5',  'FL005', '2026-02-05 09:00:00'),
('admin6',  'FL006', '2026-02-06 09:00:00'),
('admin7',  'FL007', '2026-02-07 09:00:00'),
('admin8',  'FL008', '2026-02-08 09:00:00'),
('admin9',  'FL009', '2026-02-09 09:00:00'),
('admin10', 'FL010', '2026-02-10 09:00:00');

-- 10. Is_Belong_To (references Airline + Flight)
INSERT INTO Is_Belong_To (airline_name, flight_number) VALUES
('SkyWings',     'FL001'),
('AirNova',      'FL002'),
('BlueSky',      'FL003'),
('StarAir',      'FL004'),
('PacificJet',   'FL005'),
('AtlantaFly',   'FL006'),
('Sunrise Air',  'FL007'),
('PolarRoute',   'FL008'),
('CoastalWings', 'FL009'),
('MountainAir',  'FL010');
