
# Testing Results — Movie Theatre Booking System

## 1. Overview

The Movie Theatre Booking System was tested to verify its main database operations, data retrieval functionality, booking workflow, cancellation process, and integrity constraints.

Testing was performed using sample records stored in the MySQL database and through the Python menu-driven application.

## 2. Functional Test Cases

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| T01 | Retrieve movies and showtimes | Movie and screening details are displayed |
| T02 | Check seat availability | Seats are displayed with their availability status |
| T03 | Create a booking with valid IDs | Booking is created successfully |
| T04 | Cancel an existing confirmed booking | Booking status changes to Cancelled |
| T05 | Check availability after cancellation | Cancelled seat becomes available again |
| T06 | View all bookings (staff) | Booking records are displayed |
| T07 | Generate seat availability report | Total, booked, and available seats are displayed |

## 3. Invalid and Edge Case Tests

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| T08 | Attempt to book an already booked seat for the same screening | Duplicate booking is rejected |
| T09 | Enter an invalid screening ID | Application displays screening not found |
| T10 | Enter non-numeric input for an ID | Application displays validation message |

## 4. Testing Summary

Testing covered movie and screening retrieval, seat availability, booking creation and cancellation, staff reporting, and invalid inputs. The test scenarios were designed to verify the application's core functionality and database integrity rules.

## 5. Notes

Actual outputs and screenshots should be maintained in the `screenshots/` folder. Test outcomes in this document should be updated to reflect the final verified execution results.
