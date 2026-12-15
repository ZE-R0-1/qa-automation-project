import pytest

from api.booking_client import BookingClient
from api.test_data import make_booking


@pytest.fixture(scope="session")
def client():
    return BookingClient()


@pytest.fixture(scope="session")
def token(client):
    response = client.create_token()
    assert response.status_code == 200
    return response.json()["token"]


@pytest.fixture
def booking_data():
    return make_booking()


@pytest.fixture
def created_booking(client, token, booking_data):
    """테스트용 예약을 만들고, 테스트가 끝나면 지운다."""
    response = client.create_booking(booking_data)
    assert response.status_code == 200
    booking_id = response.json()["bookingid"]
    yield booking_id, booking_data
    client.delete_booking(booking_id, token)
