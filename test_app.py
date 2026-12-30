import pytest
from app import app, init_db, seedServices, getDb


@pytest.fixture
def client(tmp_path):
    app.config["DB"] = str(tmp_path / "test.db")
    app.config["TESTING"] = True
    init_db()
    seedServices()
    return app.test_client()


def bookingData(**overrides):
    data = {
        "name": "Sam",
        "phone": "0821234567",
        "serviceID": "1",
        "date": "2027-01-15",
        "time": "10:00",
    }
    data.update(overrides)
    return data


def countBookings():
    conn = getDb()
    total = conn.execute("SELECT COUNT(*) FROM bookings").fetchone()[0]
    conn.close()
    return total


def testHomePageListsServices(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Testing" in response.data


def testValidBookingIsSaved(client):
    client.post("/book", data=bookingData())
    assert countBookings() == 1


def testDoubleBookingIsRefused(client):
    client.post("/book", data=bookingData())
    response = client.post("/book", data=bookingData(name="Alex"), follow_redirects=True)
    assert countBookings() == 1
    assert b"already booked" in response.data


def testDifferentTimeIsAllowed(client):
    client.post("/book", data=bookingData())
    client.post("/book", data=bookingData(time="11:00"))
    assert countBookings() == 2


def testMissingFieldsRejected(client):
    response = client.post("/book", data=bookingData(name=""), follow_redirects=True)
    assert countBookings() == 0
    assert b"fill in every field" in response.data