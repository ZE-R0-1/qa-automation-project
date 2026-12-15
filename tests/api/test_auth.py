import pytest


@pytest.mark.smoke
def test_create_token_success(client):
    response = client.create_token()
    assert response.status_code == 200
    assert response.json().get("token"), "토큰이 발급되어야 함"


def test_create_token_wrong_password(client):
    response = client.create_token(password="wrong-password")
    # Restful Booker는 인증에 실패해도 200을 돌려주고 본문에 실패 사유를 담는다.
    assert response.status_code == 200
    assert "token" not in response.json()
    assert response.json().get("reason") == "Bad credentials"
