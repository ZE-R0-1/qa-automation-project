# 🧪 QA Automation Project

Selenium·Pytest로 만든 **웹 UI 자동화 테스트**와 requests로 만든 **API 자동화 테스트**를 GitHub Actions에서 **스모크 / 회귀**로 나눠 실행합니다.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Selenium](https://img.shields.io/badge/Selenium-4.x-green)
![Pytest](https://img.shields.io/badge/Pytest-9.x-yellow)
![requests](https://img.shields.io/badge/requests-API_test-orange)
![CI](https://github.com/judeinit/qa-automation-project/actions/workflows/test.yml/badge.svg)

---

## 🛠 기술 스택

| 분류 | 기술 |
|------|------|
| 언어 | Python 3.11 |
| UI 자동화 | Selenium, Pytest |
| API 자동화 | requests, Pytest |
| CI | GitHub Actions (스모크 / 회귀 분리, 매일 자동 실행) |
| 리포트 | pytest-html, 실패 시 스크린샷·HTML 자동 저장 |
| 디자인 패턴 | Page Object Model (UI), API Client (API) |

---

## 📁 프로젝트 구조

```
qa-automation-project/
├── .github/workflows/test.yml   # CI: push=스모크, 매일=회귀
├── api/
│   ├── booking_client.py        # API 호출을 감싼 클라이언트
│   └── test_data.py             # 테스트용 예약 데이터
├── pages/                       # Page Object Model
│   ├── login_page.py
│   ├── inventory_page.py
│   └── cart_page.py
├── tests/
│   ├── api/                     # API 테스트
│   │   ├── conftest.py          # 클라이언트·토큰·테스트 예약 픽스처
│   │   ├── test_auth.py
│   │   └── test_booking.py
│   ├── test_login.py            # UI: 로그인
│   └── test_inventory_cart.py   # UI: 상품 목록·장바구니
├── conftest.py                  # 드라이버 픽스처, 실패 시 스크린샷 저장
├── pytest.ini                   # smoke 마커 등록
└── requirements.txt
```

---

## 🚦 스모크 / 회귀 테스트

[토스 QA 플랫폼 팀 글](https://judeinit.github.io/posts/toss-qa-platform/)에서 배운 "스모크 → 회귀" 구조를 적용했습니다.

| 구분 | 언제 | 무엇을 | 테스트 수 |
|---|---|---|---|
| **스모크** | push, PR마다 | 핵심 기능만 빠르게 (`@pytest.mark.smoke`) | 5개 |
| **회귀** | 매일 오전 9시 17분(KST), 수동 실행 | 전체 테스트 | 18개 |

스모크 테스트: 토큰 발급, 예약 목록 조회, 예약 생성 (API) / 로그인 성공, 상품 목록 표시 (UI)

---

## ✅ 테스트 시나리오

### 🌐 API 테스트 — [Restful Booker](https://restful-booker.herokuapp.com) (호텔 예약 API)

| 테스트 | 내용 | 스모크 |
|---|---|:-:|
| test_create_token_success | 토큰 발급 | ✅ |
| test_create_token_wrong_password | 잘못된 비밀번호면 토큰 없이 실패 사유 반환 | |
| test_get_booking_ids | 예약 목록 조회 | ✅ |
| test_create_booking | 예약 생성, 응답 값이 보낸 값과 같은지 | ✅ |
| test_get_booking | 예약 상세 조회 | |
| test_update_booking | 예약 전체 수정 후 조회해도 바뀐 값인지 | |
| test_partial_update_booking | 일부 수정 시 나머지 값은 그대로인지 | |
| test_update_without_token_is_forbidden | 토큰 없이 수정하면 403 | |
| test_delete_booking | 삭제 후 조회하면 404 | |
| test_create_booking_with_various_names | 한글, 따옴표, 50자 이름으로 예약 생성 | |

### 🔐 UI 테스트 — [Sauce Demo](https://www.saucedemo.com)

| 테스트 | 내용 | 스모크 |
|---|---|:-:|
| test_login_success | 정상 로그인 | ✅ |
| test_login_wrong_password | 잘못된 비밀번호 오류 메시지 | |
| test_login_empty_username | 아이디 미입력 오류 메시지 | |
| test_product_count | 상품 6개 표시 | ✅ |
| test_add_to_cart | 장바구니 담기 | |
| test_remove_from_cart | 장바구니에서 빼기 | |

---

## ⚙️ 설치 및 실행

```bash
pip install -r requirements.txt

# 스모크 테스트만
python -m pytest -m smoke -v

# 전체(회귀) 테스트
python -m pytest -v

# API 테스트만
python -m pytest tests/api -v

# 헤드리스 모드 (CI 환경)
python -m pytest -v --headless

# 브라우저 창 유지 (디버깅용)
python -m pytest -v --keep-open
```

---

## 💡 주요 구현 내용

- **Page Object Model / API Client**: 테스트 코드가 화면 요소나 URL을 직접 다루지 않도록 분리
- **pytest fixture**: 테스트용 예약을 만들고 테스트가 끝나면 지우는 정리(teardown)까지 자동화
- **smoke 마커 + CI 분기**: push마다 빠른 확인, 매일 전체 회귀
- **실패 증거 자동 저장**: 실패한 순간의 스크린샷과 HTML을 CI 아티팩트로 저장
- 정상·실패·경계값(한글, 특수문자, 긴 이름) 케이스 포함

## 📝 관련 글

- [한 번도 안 돌던 CI를 켰더니 테스트가 깨졌다 — 실패 스크린샷으로 원인 찾기](https://judeinit.github.io/posts/ci-failed-cart-test/)
