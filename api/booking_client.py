import requests

BASE_URL = "https://restful-booker.herokuapp.com"


class BookingClient:
    """Restful Booker API를 호출하는 클라이언트.

    UI 테스트의 Page Object처럼, 테스트 코드가 URL과 헤더를 직접 다루지 않도록 감싼다.
    """

    def __init__(self, base_url=BASE_URL, timeout=15):
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def create_token(self, username="admin", password="password123"):
        return self.session.post(
            f"{self.base_url}/auth",
            json={"username": username, "password": password},
            timeout=self.timeout,
        )

    def get_booking_ids(self, **filters):
        return self.session.get(f"{self.base_url}/booking", params=filters, timeout=self.timeout)

    def get_booking(self, booking_id):
        return self.session.get(f"{self.base_url}/booking/{booking_id}", timeout=self.timeout)

    def create_booking(self, booking):
        return self.session.post(f"{self.base_url}/booking", json=booking, timeout=self.timeout)

    def update_booking(self, booking_id, booking, token):
        return self.session.put(
            f"{self.base_url}/booking/{booking_id}",
            json=booking,
            cookies={"token": token},
            timeout=self.timeout,
        )

    def partial_update_booking(self, booking_id, fields, token=None):
        cookies = {"token": token} if token else None
        return self.session.patch(
            f"{self.base_url}/booking/{booking_id}",
            json=fields,
            cookies=cookies,
            timeout=self.timeout,
        )

    def delete_booking(self, booking_id, token):
        return self.session.delete(
            f"{self.base_url}/booking/{booking_id}",
            cookies={"token": token},
            timeout=self.timeout,
        )
