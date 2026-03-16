# Phase 2: Python 중급 (3주)

> **목표:** 데코레이터, 제너레이터, 컨텍스트 매니저를 이해하고 직접 작성할 수 있는 수준
> **완료 기준:** 배치고 코드의 @app.get이 뭘 하는지 자기 말로 설명 가능 + 데코레이터 3개 직접 구현

---

## 📅 주차별 학습 가이드

### 1주차: 데코레이터 (@)

#### 이해해야 할 흐름
```
일급 객체 → 클로저 → 데코레이터
(함수를 변수에 담기) → (외부 변수 기억) → (함수를 감싸서 기능 추가)
```

#### 배울 개념
- **일급 객체(First-class function)** — 함수를 변수에 담고, 인자로 전달하고, 반환할 수 있다
- **클로저(Closure)** — 외부 함수의 변수를 기억하는 내부 함수
- **데코레이터 원리** — 함수를 받아서 기능을 추가한 새 함수를 반환
- **@구문** — `@decorator`는 `func = decorator(func)`의 문법적 설탕
- **인자 있는 데코레이터** — `@retry(max_attempts=3)` 같은 패턴
- **functools.wraps** — 데코레이터가 원래 함수 정보를 보존하게 하는 도구

#### 연습 파일
- `exercises/ex01_first_class.py` — 일급 객체 연습
- `exercises/ex02_closures.py` — 클로저 연습
- `exercises/ex03_decorators.py` — 데코레이터 구현 연습

#### 배치고 연결
배치고 FastAPI 코드에서:
1. `@app.get`, `@app.post` 데코레이터가 어떤 역할을 하는지 추적
2. `@router.get` vs `@app.get`의 차이점 확인
3. 커스텀 데코레이터가 있다면 분석

---

### 2주차: 제너레이터 & 컨텍스트 매니저

#### 배울 개념
- **yield** — 값을 하나씩 "내보내는" 함수. return과 달리 함수가 멈추지 않음
- **제너레이터 vs 리스트** — 대량 데이터 처리 시 메모리 효율
- **with문 (Context Manager)** — 리소스를 안전하게 열고 닫기
- **__enter__ / __exit__** — 컨텍스트 매니저의 내부 동작
- **FastAPI의 Depends + yield** — DB 연결 패턴이 바로 이것!

#### 핵심 비유
```
제너레이터 = 자판기 (한 번에 하나씩 내보냄, 전체를 메모리에 올리지 않음)
리스트 = 뷔페 (전부 한꺼번에 준비, 메모리 많이 차지)

with문 = "쓰고 나면 자동으로 정리" 계약서
  with open("file.txt") as f:  → 파일 열고
      data = f.read()           → 사용하고  
  # with 블록 벗어나면 자동으로 f.close()
```

#### 연습 파일
- `exercises/ex04_generators.py` — 제너레이터 연습
- `exercises/ex05_context_managers.py` — 컨텍스트 매니저 연습

#### 배치고 연결
배치고 코드에서 `get_db()` 함수를 찾아보자:
```python
# 이런 패턴이 있을 거야:
def get_db():
    db = SessionLocal()
    try:
        yield db        # ← 제너레이터!
    finally:
        db.close()       # ← 자동 정리!
```
이 코드가 왜 이렇게 생겼는지, yield가 여기서 뭘 하는지 이해하는 게 2주차의 핵심.

---

### 3주차: 모듈 & 패키지 구조

#### 배울 개념
- **모듈** — .py 파일 하나 = 모듈 하나
- **패키지** — 폴더 + `__init__.py` = 패키지
- **import 구조** — `from app.routers import drivers` 같은 경로
- **순환 import** — A가 B를 import하고, B가 A를 import하면? 에러!
- **__init__.py** — 패키지 초기화, 외부에 공개할 것 선택

#### 배치고 연결
배치고 프로젝트의 폴더 구조를 분석:
```
app/
├── main.py          ← FastAPI 앱 시작점
├── routers/         ← API 엔드포인트들
│   ├── __init__.py
│   ├── drivers.py
│   └── partners.py
├── models/          ← DB 모델 (테이블 구조)
├── schemas/         ← Pydantic 모델 (요청/응답)
├── services/        ← 비즈니스 로직
└── config.py        ← 설정값
```
각 폴더가 왜 이렇게 나뉘어 있는지, 어떤 파일이 어떤 파일을 import하는지 추적!

---

## 🛠 실습 프로젝트

### Part A: 배치고 코드 분석 보고서 (`project/baechigo_analysis.md`)

배치고 FastAPI 코드에서 Phase 2 개념이 사용된 부분을 찾아 분석:

1. **데코레이터 사용 부분 5개** 찾아서 "이게 뭘 하는 건지" 주석으로 설명
2. **yield 사용 부분** (get_db 등) 찾아서 동작 흐름 설명
3. **프로젝트 폴더 구조** 그려보고, 각 폴더의 역할 문서화

### Part B: 실용 데코레이터 3개 구현 (`project/decorators.py`)

1. **@timer** — 함수 실행시간 측정 (성능 모니터링용)
2. **@log_call** — 함수 호출 시 인자와 반환값 로깅
3. **@retry(max_attempts=3)** — 실패 시 자동 재시도 (외부 API 호출용)

---

## 📊 Phase 2 셀프 체크

| # | 질문 | ✅ |
|---|------|-----|
| 1 | "함수가 일급 객체"라는 게 무슨 뜻인지 설명할 수 있나? | ⬜ |
| 2 | 클로저가 뭔지, 실제 사용 예시를 들 수 있나? | ⬜ |
| 3 | `@app.get("/path")`이 내부적으로 뭘 하는지 설명할 수 있나? | ⬜ |
| 4 | yield와 return의 차이를 설명할 수 있나? | ⬜ |
| 5 | FastAPI의 get_db() 함수가 왜 yield를 쓰는지 설명할 수 있나? | ⬜ |
| 6 | with문이 내부적으로 뭘 하는지 설명할 수 있나? | ⬜ |
| 7 | @timer 데코레이터를 빈 파일에서 구현할 수 있나? | ⬜ |

> 7개 중 5개 이상 ✅면 Phase 3로!
