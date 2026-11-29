
USE MovieTheatreDB;

-- 1. Retrieve movies and their showtimes using JOIN
SELECT
    s.screening_id,
    m.movie_title,
    m.genre,
    t.theatre_name,
    s.screening_date,
    s.screening_time
FROM Screening s
JOIN Movie m ON s.movie_id = m.movie_id
JOIN Theatre t ON s.theatre_id = t.theatre_id
ORDER BY s.screening_date, s.screening_time;


-- 2. Check seat availability for a screening
SELECT
    se.seat_id,
    se.seat_number,
    CASE
        WHEN b.booking_id IS NULL THEN 'Available'
        ELSE 'Booked'
    END AS seat_status
FROM Screening s
JOIN Seat se ON se.theatre_id = s.theatre_id
LEFT JOIN Booking b
    ON b.seat_id = se.seat_id
    AND b.screening_id = s.screening_id
    AND b.booking_status = 'Confirmed'
WHERE s.screening_id = 1
ORDER BY se.seat_id;


-- 3. Retrieve all bookings with customer and movie details
SELECT
    b.booking_id,
    c.customer_name,
    m.movie_title,
    s.screening_date,
    s.screening_time,
    se.seat_number,
    b.booking_status
FROM Booking b
JOIN Customer c ON b.customer_id = c.customer_id
JOIN Screening s ON b.screening_id = s.screening_id
JOIN Movie m ON s.movie_id = m.movie_id
JOIN Seat se ON b.seat_id = se.seat_id
ORDER BY b.booking_id;


-- 4. Aggregate booked and available seats for each screening
SELECT
    s.screening_id,
    m.movie_title,
    t.theatre_name,
    COUNT(se.seat_id) AS total_seats,
    COUNT(b.booking_id) AS booked_seats,
    COUNT(se.seat_id) - COUNT(b.booking_id) AS available_seats
FROM Screening s
JOIN Movie m ON s.movie_id = m.movie_id
JOIN Theatre t ON s.theatre_id = t.theatre_id
JOIN Seat se ON se.theatre_id = t.theatre_id
LEFT JOIN Booking b
    ON b.seat_id = se.seat_id
    AND b.screening_id = s.screening_id
    AND b.booking_status = 'Confirmed'
GROUP BY
    s.screening_id,
    m.movie_title,
    t.theatre_name
ORDER BY s.screening_id;


-- 5. Find seats that are currently available for a screening
SELECT
    se.seat_id,
    se.seat_number
FROM Seat se
WHERE se.theatre_id = (
    SELECT theatre_id
    FROM Screening
    WHERE screening_id = 1
)
AND se.seat_id NOT IN (
    SELECT seat_id
    FROM Booking
    WHERE screening_id = 1
      AND booking_status = 'Confirmed'
);


-- 6. Create a booking
INSERT INTO Booking
(customer_id, screening_id, seat_id, booking_status)
VALUES (1, 1, 1, 'Confirmed');


-- 7. Cancel a booking
UPDATE Booking
SET booking_status = 'Cancelled'
WHERE booking_id = 1
AND booking_status = 'Confirmed';


-- 8. View bookings for a specific customer
SELECT
    b.booking_id,
    m.movie_title,
    s.screening_date,
    s.screening_time,
    se.seat_number,
    b.booking_status
FROM Booking b
JOIN Screening s ON b.screening_id = s.screening_id
JOIN Movie m ON s.movie_id = m.movie_id
JOIN Seat se ON b.seat_id = se.seat_id
WHERE b.customer_id = 1
ORDER BY b.booking_id;
