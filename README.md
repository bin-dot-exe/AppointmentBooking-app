# Booking App
Appointment booking web app built with Flask and SQLite. Customers choose a service, date and time, and the app refuses double bookings.

## Features
- Service list shown on the booking page
- Booking form with validation
- Double-booking protection: the database rejects a second booking for the same date and time
- Friendly error and success messages
## Features
- Service list shown on the booking page
- Booking form with validation (all fields required)
- Double-booking protection enforced by the database
- Owner login (hashed password, session-based) and a bookings dashboard
- Automated tests with pytest

## Tech stack
- Python, Flask
- SQLite
- HTML and CSS
- pytest

## Run it
1. pip install flask pytest
2. python app.py
3. Open http://127.0.0.1:5000

##  automated tests
pytest -v

