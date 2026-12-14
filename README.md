# 🧪 QA Automation Project

Selenium과 Pytest를 활용한 웹 자동화 테스트 및 Postman을 활용한 API 테스트를 구현했습니다.

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Selenium](https://img.shields.io/badge/Selenium-4.x-green)
![Pytest](https://img.shields.io/badge/Pytest-9.0-yellow)
![CI](https://github.com/judeinit/qa-automation-project/actions/workflows/test.yml/badge.svg)

---

## 🛠 기술 스택

| 분류 | 기술 |
|------|------|
| 언어 | Python 3.14 |
| 자동화 테스트 | Selenium, Pytest |
| API 테스트 | Postman |
| CI/CD | GitHub Actions |
| 디자인 패턴 | Page Object Model (POM) |

---

## 📁 프로젝트 구조

```
qa-automation-project/
├── .github/
│   └── workflows/
│       └── test.yml        # GitHub Actions CI/CD
├── pages/                  # Page Object Model
│   ├── login_page.py       # 로그인 페이지 객체
│   ├── inventory_page.py   # 상품 목록 페이지 객체
│   └── cart_page.py        # 장바구니 페이지 객체
├── tests/                  # 테스트 코드
│   ├── test_login.py       # 로그인 테스트
│   └── test_inventory_cart.py  # 상품/장바구니 테스트
└── conftest.py             # 공통 설정 (드라이버 픽스처)
```

---

## ✅ 테스트 시나리오

### 🔐 로그인 테스트 (`test_login.py`)

| 테스트 케이스 | 내용 | 결과 |
|--------------|------|------|
| test_login_success | 정상 아이디/비밀번호로 로그인 | ✅ PASSED |
| test_login_wrong_password | 잘못된 비밀번호 입력 시 오류 메시지 확인 | ✅ PASSED |
| test_login_empty_username | 아이디 미입력 시 오류 메시지 확인 | ✅ PASSED |

### 🛒 상품 목록 / 장바구니 테스트 (`test_inventory_cart.py`)

| 테스트 케이스 | 내용 | 결과 |
|--------------|------|------|
| test_product_count | 상품 목록 6개 표시 확인 | ✅ PASSED |
| test_add_to_cart | 상품 장바구니 추가 확인 | ✅ PASSED |
| test_remove_from_cart | 장바구니 상품 제거 확인 | ✅ PASSED |

---

## 🌐 API 테스트 (Postman)

테스트 대상: [Restful Booker](https://restful-booker.herokuapp.com) (호텔 예약 API)

| 테스트 케이스 | Method | 내용 |
|--------------|--------|------|
| 토큰 발급 | POST /auth | 상태코드 200, 토큰 존재 확인 |
| 예약 목록 조회 | GET /booking | 예약 목록 정상 반환 확인 |
| 예약 상세 조회 | GET /booking/{id} | 특정 예약 정보 확인 |
| 예약 생성 | POST /booking | 예약 생성 및 데이터 검증 |

---

## ⚙️ 설치 및 실행

```bash
# 라이브러리 설치
pip install selenium pytest pytest-html

# 전체 테스트 실행
python -m pytest tests/ -v

# 브라우저 창 유지하며 실행 (디버깅용)
python -m pytest tests/ -v --keep-open

# 헤드리스 모드 실행 (CI 환경)
python -m pytest tests/ -v --headless
```

---

## 🔄 CI/CD

GitHub Actions를 통해 `main` 브랜치에 push할 때마다 테스트가 자동으로 실행됩니다.

- 트리거: `push` / `pull_request` on `main`
- 실행 환경: `ubuntu-latest`
- 자동 설치: Python, Chrome, Selenium, Pytest

---

## 💡 주요 구현 내용

- **Page Object Model(POM)** 패턴 적용으로 유지보수성 향상
- **pytest fixture**를 활용한 드라이버 공통 설정
- **정상/실패 케이스** 모두 커버하는 테스트 시나리오 설계
- **GitHub Actions**를 통한 CI/CD 파이프라인 구축
- **Postman Tests** 탭을 활용한 API 자동 검증
