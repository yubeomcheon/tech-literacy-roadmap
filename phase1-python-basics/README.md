# Phase 1: Python 기초 탄탄화 (3주)

> **목표:** 함수, 클래스, 예외처리, 타입힌트를 "자신 있게" 쓸 수 있는 수준
> **완료 기준:** Driver 클래스를 빈 파일에서 Google 없이 30분 이내 완성

---

## 📅 주차별 학습 가이드

### 1주차: 함수 & 데이터 구조

#### 배울 개념
- **함수 설계 원칙** — 하나의 함수는 하나의 일만. 이름만 보고 뭘 하는지 알 수 있게
- **매개변수 종류** — 위치 인자, 키워드 인자, *args, **kwargs
- **반환값** — return vs print의 차이. 여러 값 반환(tuple)
- **리스트/딕셔너리 컴프리헨션** — `[x for x in items if x > 0]`
- **람다(lambda)** — 짧은 일회용 함수. `sorted(drivers, key=lambda d: d.name)`

#### 연습 파일
- `exercises/ex01_functions.py` — 함수 설계 연습 5문제
- `exercises/ex02_data_structures.py` — 컴프리헨션 & 데이터 처리 5문제

#### 배치고 연결
배치고 백엔드 코드에서 함수를 하나 골라서:
1. 그 함수의 이름을 보고 "뭘 하는 함수인지" 추측해보기
2. 매개변수와 반환값 확인하기
3. 함수 안에서 일어나는 일을 한 줄씩 한국어로 설명해보기

---

### 2주차: 클래스 & 객체지향

#### 배울 개념
- **클래스란?** — 데이터와 그 데이터를 다루는 함수를 묶은 "설계도"
- **__init__, self** — 객체가 만들어질 때 초기화하는 방법
- **메서드** — 클래스 안의 함수. self를 통해 데이터에 접근
- **상속(Inheritance)** — 기존 클래스를 확장. Pydantic BaseModel이 바로 이것
- **매직 메서드** — `__str__`, `__repr__`, `__len__`, `__eq__`

#### 비유로 이해하기
```
클래스 = 드라이버 등록 양식 (설계도)
객체(인스턴스) = 실제로 작성된 등록 양식 (김철수의 양식, 이영희의 양식)
__init__ = 양식을 처음 작성하는 행위
self = "이 양식" (각 양식이 자기 자신을 가리킴)
메서드 = 이 양식으로 할 수 있는 행동 (배차하기, 상태 변경하기)
상속 = 기본 양식을 복사해서 추가 항목을 붙인 확장 양식
```

#### 연습 파일
- `exercises/ex03_classes.py` — 클래스 구현 연습 5문제

#### 배치고 연결
배치고 코드에서 Pydantic 모델(BaseModel을 상속한 클래스)을 하나 찾아서:
1. 어떤 속성(필드)이 있는지 확인
2. BaseModel을 상속했다는 게 무슨 뜻인지 생각해보기
3. 이 모델이 어디서 사용되는지 추적해보기

---

### 3주차: 예외처리 & 타입 힌트

#### 배울 개념
- **try / except / finally** — 에러가 나도 프로그램이 죽지 않게
- **에러 종류** — TypeError, ValueError, KeyError, AttributeError 각각의 의미
- **커스텀 예외** — `class DriverNotFoundError(Exception):` 직접 만들기
- **타입 힌트** — `def get_driver(id: int) -> Driver:` 입출력 타입 명시
- **typing 모듈** — `Optional`, `List`, `Dict`, `Union`

#### 왜 중요한가
```python
# 타입 힌트 없이 — 이 함수가 뭘 받고 뭘 반환하는지 모름
def process(data):
    ...

# 타입 힌트 있으면 — 한눈에 파악 가능
def process(data: List[Driver]) -> Dict[str, int]:
    ...
```

FastAPI는 타입 힌트를 기반으로 자동 검증과 문서화를 하기 때문에, 타입 힌트는 선택이 아니라 필수야.

#### 연습 파일
- `exercises/ex04_exceptions.py` — 예외처리 연습 5문제
- `exercises/ex05_type_hints.py` — 타입 힌트 연습 5문제

---

## 🛠 실습 프로젝트: 드라이버 관리 시스템

### 목표
Claude 없이, 드라이버와 파트너사를 관리하는 Python 클래스를 직접 작성

### 파일
`project/driver_manager.py`

### 요구사항

#### 1. Driver 클래스
```
속성: name(str), phone(str), region(str), status(str, 기본값="active")
메서드:
  - deactivate() → status를 "inactive"로 변경
  - activate() → status를 "active"로 변경
  - __str__() → "Driver(김철수, 서울, active)" 형태로 출력
  - __repr__() → 디버깅용 출력
  - __eq__() → phone이 같으면 같은 드라이버로 판단
```

#### 2. Partner 클래스
```
속성: company_name(str), contact(str), drivers(List[Driver], 기본값=[])
메서드:
  - add_driver(driver: Driver) → 드라이버 추가. 중복 phone이면 DuplicatePhoneError 발생
  - remove_driver(phone: str) → phone으로 드라이버 제거. 없으면 DriverNotFoundError 발생
  - get_active_drivers() → 활성 드라이버 목록 반환
  - get_driver_count() → 전체/활성/비활성 드라이버 수를 dict로 반환
  - __len__() → 전체 드라이버 수 반환
```

#### 3. DriverManager 클래스
```
속성: partners(Dict[str, Partner])
메서드:
  - add_partner(partner: Partner) → 파트너사 추가
  - find_drivers_by_region(region: str) → 모든 파트너사에서 해당 지역 드라이버 검색
  - get_stats() → 전체 통계 dict 반환 (총 파트너수, 총 드라이버수, 지역별 드라이버수)
  - search_driver(phone: str) → phone으로 드라이버 검색. 어느 파트너사인지도 반환
```

#### 4. 커스텀 예외
```python
class DriverNotFoundError(Exception): ...
class DuplicatePhoneError(Exception): ...
class PartnerNotFoundError(Exception): ...
```

#### 5. 모든 함수에 타입 힌트 적용

#### 6. (도전) CLI 인터페이스
터미널에서 메뉴를 선택해서 동작하는 간단한 인터페이스:
```
=== 드라이버 관리 시스템 ===
1. 파트너사 추가
2. 드라이버 추가
3. 드라이버 검색
4. 지역별 드라이버 조회
5. 전체 통계
6. 종료
선택: _
```

### 완료 기준
- [ ] Driver, Partner, DriverManager 클래스가 정상 동작
- [ ] 커스텀 예외 3개가 적절한 상황에서 발생
- [ ] 모든 함수에 타입 힌트 적용
- [ ] 터미널에서 실행하면 정상 동작
- [ ] (도전) CLI 인터페이스로 조작 가능

### 진행 방법
1. `project/driver_manager.py`를 열고 직접 코딩 시작
2. **막히면 10분 먼저 시도** → 그래도 안 되면 Claude에게 "여기까지 했는데 이 부분에서 막혔어"로 질문
3. 완성 후 Claude에게 리뷰 요청: `"README.md 요구사항 기준으로 리뷰해줘"`

---

## 📊 Phase 1 셀프 체크

Phase 1을 마쳤다면 아래 질문에 답해보자:

| # | 질문 | 자신있게 답할 수 있나? |
|---|------|----------------------|
| 1 | `*args`와 `**kwargs`의 차이를 설명할 수 있나? | ⬜ |
| 2 | 리스트 컴프리헨션으로 필터링+변환을 한 줄에 할 수 있나? | ⬜ |
| 3 | 클래스의 `__init__`과 `self`가 왜 필요한지 설명할 수 있나? | ⬜ |
| 4 | 상속이 뭔지, 어떤 상황에서 쓰는지 설명할 수 있나? | ⬜ |
| 5 | try/except에서 어떤 에러를 잡아야 하는지 판단할 수 있나? | ⬜ |
| 6 | `Optional[str]`이 무슨 뜻인지 설명할 수 있나? | ⬜ |
| 7 | Driver 클래스를 빈 파일에서 30분 안에 구현할 수 있나? | ⬜ |

> 7개 중 5개 이상 ✅면 Phase 2로!
> 5개 미만이면 부족한 부분 exercises를 다시 풀어보기
