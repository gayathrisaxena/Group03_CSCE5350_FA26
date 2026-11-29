
USE MovieTheatreDB;

-- ==============================
-- MOVIES
-- ==============================

INSERT INTO Movie (movie_title, genre) VALUES
('Interstellar', 'Sci-Fi'),
('Inception', 'Sci-Fi Thriller'),
('The Dark Knight', 'Action');

-- ==============================
-- THEATRES
-- ==============================

INSERT INTO Theatre (theatre_name) VALUES
('Screen 1'),
('Screen 2');

-- ==============================
-- SCREENINGS
-- ==============================

INSERT INTO Screening
(movie_id, theatre_id, screening_date, screening_time)
VALUES
(1, 1, '2026-12-03', '10:00:00'),
(2, 1, '2026-12-03', '14:00:00'),
(3, 2, '2026-12-03', '18:00:00');

-- ==============================
-- SEATS
-- ==============================

INSERT INTO Seat (theatre_id, seat_number) VALUES
(1, 'A1'),
(1, 'A2'),
(1, 'A3'),
(1, 'A4'),
(1, 'A5'),
(1, 'B1'),
(1, 'B2'),
(1, 'B3'),
(2, 'A1'),
(2, 'A2'),
(2, 'A3'),
(2, 'A4'),
(2, 'A5'),
(2, 'B1'),
(2, 'B2'),
(2, 'B3');

-- ==============================
-- CUSTOMERS
-- ==============================

INSERT INTO Customer (customer_name) VALUES
('Alice Johnson'),
('Bob Smith'),
('Charlie Brown'),
('Diana Wilson'),
('Ethan Davis');
