
import mysql.connector

# ==============================
# DATABASE CONNECTION
# ==============================

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="MovieTheatreDB"
)

cursor = conn.cursor()


# ==============================
# 1. VIEW MOVIES AND SHOWTIMES
# ==============================

def view_movies_and_showtimes():
    query = """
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
    """

    cursor.execute(query)
    results = cursor.fetchall()

    print("\n========== MOVIES & SHOWTIMES ==========")

    if not results:
        print("No screenings available.")

    for row in results:
        print(
            f"Screening ID: {row[0]} | "
            f"Movie: {row[1]} | Genre: {row[2]} | "
            f"Theatre: {row[3]} | Date: {row[4]} | Time: {row[5]}"
        )


# ==============================
# 2. CHECK AVAILABLE SEATS
# ==============================

def check_available_seats():
    try:
        screening_id = int(input("Enter Screening ID: "))

        query = """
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
            WHERE s.screening_id = %s
            ORDER BY se.seat_id;
        """

        cursor.execute(query, (screening_id,))
        results = cursor.fetchall()

        print("\n========== SEAT AVAILABILITY ==========")

        if not results:
            print("Screening not found.")

        for row in results:
            print(
                f"Seat ID: {row[0]} | "
                f"Seat Number: {row[1]} | "
                f"Status: {row[2]}"
            )

    except ValueError:
        print("Please enter a valid Screening ID.")


# ==============================
# 3. CREATE BOOKING
# ==============================

def create_booking():
    try:
        customer_id = int(input("Enter Customer ID: "))
        screening_id = int(input("Enter Screening ID: "))
        seat_id = int(input("Enter Seat ID: "))

        query = """
            INSERT INTO Booking
                (customer_id, screening_id, seat_id, booking_status)
            VALUES (%s, %s, %s, 'Confirmed')
        """

        cursor.execute(query, (customer_id, screening_id, seat_id))
        conn.commit()

        print("\nBooking created successfully!")

    except ValueError:
        conn.rollback()
        print("Please enter valid numeric IDs.")

    except mysql.connector.Error as error:
        conn.rollback()
        print("Booking failed:", error)


# ==============================
# 4. CANCEL BOOKING
# ==============================

def cancel_booking():
    try:
        booking_id = int(input("Enter Booking ID to cancel: "))

        query = """
            UPDATE Booking
            SET booking_status = 'Cancelled'
            WHERE booking_id = %s
            AND booking_status = 'Confirmed'
        """

        cursor.execute(query, (booking_id,))
        conn.commit()

        if cursor.rowcount > 0:
            print("Booking cancelled successfully!")
        else:
            print("Booking not found or already cancelled.")

    except ValueError:
        print("Please enter a valid Booking ID.")

    except mysql.connector.Error as error:
        conn.rollback()
        print("Cancellation failed:", error)


# ==============================
# 5. STAFF VIEW ALL BOOKINGS
# ==============================

def view_all_bookings():
    query = """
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
    """

    cursor.execute(query)
    results = cursor.fetchall()

    print("\n========== ALL BOOKING DETAILS ==========")

    if not results:
        print("No bookings found.")

    for row in results:
        print(
            f"Booking ID: {row[0]} | "
            f"Customer: {row[1]} | "
            f"Movie: {row[2]} | "
            f"Date: {row[3]} | Time: {row[4]} | "
            f"Seat: {row[5]} | Status: {row[6]}"
        )


# ==============================
# 6. STAFF SEAT AVAILABILITY REPORT
# ==============================

def staff_check_availability():
    query = """
        SELECT
            s.screening_id,
            m.movie_title,
            t.theatre_name,
            s.screening_date,
            s.screening_time,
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
            t.theatre_name,
            s.screening_date,
            s.screening_time
        ORDER BY s.screening_id;
    """

    cursor.execute(query)
    results = cursor.fetchall()

    print("\n========== STAFF SEAT AVAILABILITY ==========")

    for row in results:
        print(
            f"Screening ID: {row[0]} | "
            f"Movie: {row[1]} | Theatre: {row[2]} | "
            f"Date: {row[3]} | Time: {row[4]} | "
            f"Total Seats: {row[5]} | "
            f"Booked: {row[6]} | Available: {row[7]}"
        )


# ==============================
# MAIN MENU
# ==============================

def main():
    while True:
        print("\n===================================")
        print("     MOVIE THEATRE BOOKING SYSTEM")
        print("===================================")
        print("1. View Movies and Showtimes")
        print("2. Check Available Seats")
        print("3. Create Booking")
        print("4. Cancel Booking")
        print("5. Staff - View All Bookings")
        print("6. Staff - Seat Availability Report")
        print("7. Exit")
        print("===================================")

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            view_movies_and_showtimes()

        elif choice == "2":
            check_available_seats()

        elif choice == "3":
            create_booking()

        elif choice == "4":
            cancel_booking()

        elif choice == "5":
            view_all_bookings()

        elif choice == "6":
            staff_check_availability()

        elif choice == "7":
            print("Thank you for using Movie Theatre Booking System!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


# ==============================
# RUN APPLICATION
# ==============================

if __name__ == "__main__":
    try:
        main()

    except mysql.connector.Error as error:
        print("Database error:", error)

    finally:
        cursor.close()
        conn.close()
