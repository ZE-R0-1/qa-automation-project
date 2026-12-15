"""API 테스트에서 쓰는 예약 데이터."""


def make_booking(**overrides):
    booking = {
        "firstname": "Jude",
        "lastname": "QA",
        "totalprice": 120,
        "depositpaid": True,
        "bookingdates": {"checkin": "2026-12-20", "checkout": "2026-12-22"},
        "additionalneeds": "Breakfast",
    }
    booking.update(overrides)
    return booking
