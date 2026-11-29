# Movie Theatre Booking System

A database-driven application for managing movies, theatres, screening schedules, seat availability, customer records, and reservations using **Python** and **MySQL**.

## Project Overview

The Movie Theatre Booking System is designed to simplify movie reservation management through a relational database and a menu-driven Python application. It allows customers to browse movies and screening schedules, check seat availability, make bookings, and cancel reservations. Theatre staff can retrieve booking records and view seat-availability reports.

The project demonstrates the practical application of relational database concepts, SQL operations, data integrity constraints, database connectivity, and reservation-management workflows.

## Features

- **Movie & Showtime Retrieval** — View movie information and available screening schedules.
- **Seat Availability** — Check available seats for a selected screening.
- **Booking Creation** — Create customer reservations for selected screenings and seats.
- **Booking Cancellation** — Cancel existing reservations and update booking status.
- **Staff Booking Retrieval** — Retrieve booking records for administrative purposes.
- **Seat Availability Reporting** — View booking and availability information.
- **Data Integrity** — Utilize primary keys, foreign keys, validation, and database constraints to maintain consistency.
- **Duplicate Booking Prevention** — Prevent duplicate reservations for the same seat and screening through database validation and constraints.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| MySQL | Relational database management |
| MySQL Connector/Python | Python–MySQL connectivity |
| SQL | Database creation, retrieval, insertion, and modification |
| Visual Studio Code | Development environment |

## Database Design

The database consists of six primary entities:

- **Movie** — Stores movie details.
- **Theatre** — Stores theatre information.
- **Screening** — Connects movies and theatres with scheduled showtimes.
- **Seat** — Stores seat information associated with theatres.
- **Customer** — Stores customer records.
- **Booking** — Stores reservation records connecting customers, screenings, and seats.

The relational design uses primary keys and foreign keys to establish relationships between entities and maintain referential integrity.

## Repository Structure

```text
Group03_CSCE5350_FA26/
│
├── app.py
├── schema.sql
├── sample_data.sql
├── queries.sql
├── requirements.txt
├── testing/
├── README.md
└── Group03_Final_Report.pdf
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/gayathrisaxena/Group03_CSCE5350_FA26.git
cd Group03_CSCE5350_FA26
```

### 2. Set Up Python Environment

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**macOS/Linux**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up MySQL Database

- Ensure MySQL Server is installed and running.
- Open MySQL Workbench or your preferred MySQL client.
- Execute `schema.sql` to create the required database tables.
- Execute `sample_data.sql` to insert the sample records.

### 5. Configure Database Connection

Update the database connection settings in the Python application to match your local MySQL configuration, including your database name, username, and password.

**Important:** Do not commit personal database credentials or passwords to GitHub.

### 6. Run the Application

```bash
python app.py
```

Follow the menu displayed in the terminal to access the application's features.

## SQL Operations

The project includes SQL operations supporting:

- Data retrieval using `SELECT`
- Multi-table queries using `JOIN`
- Record insertion using `INSERT`
- Record modification using `UPDATE`
- Aggregate operations using functions such as `COUNT`
- Subqueries for seat-availability checks
- Reservation and booking-related queries

The SQL queries are available in `queries.sql`.

## Testing

Functional testing was conducted to verify the major application features, including:

- Movie and screening retrieval
- Seat availability checking
- Booking creation
- Booking cancellation
- Seat reavailability after cancellation
- Staff booking retrieval
- Seat-availability reporting
- Duplicate booking prevention
- Invalid screening identifier handling

Additional testing materials are available in the `testing/` directory.

## Project Documentation

The final project report covers the database design, entity relationships, implementation, SQL functionality, data integrity, transactions, testing results, screenshots, limitations, and future enhancements.

**Final Report:** `Group03_Final_Report.pdf`

## Team Members

| Name | Student ID |
|---|---|
| Gayathri Saxena | 11901404 |
| Yash Raj Mathur | 11901394 |

**Course:** CSCE 5350 – Fundamentals of Database Systems  
**University:** University of North Texas  
**Semester:** Fall 2026  
**Project Group:** Group 03

## Future Enhancements

Potential improvements include:

- Web-based or graphical user interface
- Customer authentication
- Online payment integration
- Automated ticket generation
- Support for multiple theatre locations
- Enhanced reporting and analytics
- Expanded testing for concurrent bookings and larger datasets

---

*Developed as a course project for CSCE 5350 – Fundamentals of Database Systems at the University of North Texas.*
