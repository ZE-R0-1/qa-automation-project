import pytest

from api.test_data import make_booking


@pytest.mark.smoke
def test_get_booking_ids(client):
    response = client.get_booking_ids()
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert "bookingid" in response.json()[0]


@pytest.mark.smoke
def test_create_booking(client, token):
    booking = make_booking(firstname="Create")
    response = client.create_booking(booking)
    assert response.status_code == 200
    body = response.json()
    assert isinstance(body["bookingid"], int)
    assert body["booking"] == booking, "응답의 예약 정보가 보낸 값과 같아야 함"
    client.delete_booking(body["bookingid"], token)


def test_get_booking(client, created_booking):
    booking_id, booking = created_booking
    response = client.get_booking(booking_id)
    assert response.status_code == 200
    assert response.json() == booking


def test_update_booking(client, token, created_booking):
    booking_id, _ = created_booking
    new_booking = make_booking(firstname="Updated", totalprice=200, depositpaid=False)
    response = client.update_booking(booking_id, new_booking, token)
    assert response.status_code == 200
    assert response.json() == new_booking
    assert client.get_booking(booking_id).json() == new_booking, "조회해도 바뀐 값이어야 함"


def test_partial_update_booking(client, token, created_booking):
    booking_id, booking = created_booking
    response = client.partial_update_booking(booking_id, {"firstname": "Partial"}, token)
    assert response.status_code == 200
    assert response.json()["firstname"] == "Partial"
    assert response.json()["lastname"] == booking["lastname"], "바꾸지 않은 값은 그대로여야 함"


def test_update_without_token_is_forbidden(client, created_booking):
    booking_id, _ = created_booking
    response = client.partial_update_booking(booking_id, {"firstname": "NoToken"})
    assert response.status_code == 403


def test_delete_booking(client, token, booking_data):
    booking_id = client.create_booking(booking_data).json()["bookingid"]
    response = client.delete_booking(booking_id, token)
    # Restful Booker는 삭제 성공 시 201을 돌려준다.
    assert response.status_code == 201
    assert client.get_booking(booking_id).status_code == 404, "삭제한 예약은 조회되지 않아야 함"


@pytest.mark.parametrize(
    "firstname", ["준영", "O'Brien", "a" * 50], ids=["korean", "apostrophe", "50-chars"]
)
def test_create_booking_with_various_names(client, token, firstname):
    booking = make_booking(firstname=firstname)
    response = client.create_booking(booking)
    assert response.status_code == 200
    assert response.json()["booking"]["firstname"] == firstname
    client.delete_booking(response.json()["bookingid"], token)
