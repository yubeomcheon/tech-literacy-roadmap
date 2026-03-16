# Phase 3: Python 비동기 & Pydantic (3주)

> **목표:** async/await를 이해하고 직접 쓸 수 있으며, Pydantic 모델을 정의하고 수정할 수 있는 수준
> **완료 기준:** Pydantic 모델을 직접 정의 가능 + async def와 def의 차이를 배치고 예시로 설명 가능
> **🎯 이 Phase가 끝나면 FastAPI 코드의 80%가 읽힌다!**

---

## 📅 주차별 학습 가이드

### 1주차: 동기 vs 비동기 개념

#### 핵심 비유
```
동기(Synchronous):
  카페에서 줄 서서 기다림. 앞사람 주문+음료 나올 때까지 다음 사람은 대기.
  
비동기(Asynchronous):
  카페에서 주문하고 진동벨 받고 자리로 감. 벨 울리면 가져옴.
  그 사이 다른 일 가능!

배치고에서:
  동기 → 드라이버 50명이 동시에 출석 체크하면 줄 서서 기다림
  비동기 → 50명 동시에 처리 가능!
```

#### 배울 개념
- **async def** — "이 함수는 기다림이 있을 수 있다"고 선언
- **await** — "여기서 기다리는 동안 다른 일 해도 돼"라고 알려주는 키워드
- **코루틴(Coroutine)** — async def로 만든 함수가 반환하는 객체
- **이벤트 루프** — 비동기 작업들을 관리하는 스케줄러

#### 연습 파일
- `exercises/ex01_async_basics.py`

---

### 2주차: asyncio 실전

#### 배울 개념
- **asyncio.gather()** — 여러 비동기 작업을 동시에 실행
- **asyncio.create_task()** — 백그라운드 작업 만들기
- **async for / async with** — 비동기 반복문과 컨텍스트 매니저
- **흔한 실수들:**
  - await 빼먹으면? → 코루틴 객체가 반환됨 (실행 안 됨!)
  - 동기 함수에서 async 함수 호출? → 안 됨!
  - time.sleep() vs asyncio.sleep() → 전자는 전체를 멈춤!

#### 연습 파일
- `exercises/ex02_asyncio_gather.py`

---

### 3주차: Pydantic 모델

#### 왜 Pydantic이 FastAPI의 핵심인가
```python
# Pydantic 없이 — 수동 검증 지옥
@app.post("/drivers")
async def create_driver(request: Request):
    data = await request.json()
    if "name" not in data:
        raise HTTPException(400, "name 필수")
    if not isinstance(data["name"], str):
        raise HTTPException(400, "name은 문자열")
    if "phone" not in data:
        raise HTTPException(400, "phone 필수")
    # ... 끝이 없음

# Pydantic 있으면 — 자동 검증!
class DriverCreate(BaseModel):
    name: str
    phone: str
    region: str

@app.post("/drivers")
async def create_driver(data: DriverCreate):
    # data는 이미 검증 완료! 잘못된 데이터는 자동 422 에러
    ...
```

#### 배울 개념
- **BaseModel** — 데이터 구조 정의 + 자동 검증
- **Field()** — 기본값, 제약조건(min_length, ge, le 등)
- **model_validator** — 여러 필드 간 관계 검증
- **요청/응답 모델 분리** — Create vs Response vs Update
- **Config / model_config** — ORM 모드, JSON 스키마 설정

#### 연습 파일
- `exercises/ex03_pydantic_basics.py`
- `exercises/ex04_pydantic_validators.py`
- `exercises/ex05_combined.py`

---

## 🛠 실습 프로젝트

### Part A: 비동기 데이터 처리기 (`project/async_processor.py`)

asyncio를 활용해서 여러 API를 동시에 호출하고 결과를 합치는 스크립트:
1. 3개의 가상 API를 asyncio.gather로 동시 호출
2. 각 API는 랜덤 시간(0.5~2초) 후 결과 반환
3. 동기 vs 비동기 실행시간 비교 출력

### Part B: 배치고용 Pydantic 모델 5개 (`project/schemas.py`)

1. **DriverCreate** — 드라이버 생성 요청 (phone 포맷 검증 포함)
2. **DriverResponse** — 드라이버 응답 (민감 정보 제외)
3. **VacancyCreate** — 공석 생성 (날짜 범위 검증)
4. **AttendanceRecord** — 출석 기록
5. **DashboardStats** — 대시보드 통계 응답

---

## 📊 Phase 3 셀프 체크

| # | 질문 | ✅ |
|---|------|-----|
| 1 | async def와 def의 차이를 배치고 예시로 설명할 수 있나? | ⬜ |
| 2 | await를 빼먹으면 어떤 일이 일어나는지 아나? | ⬜ |
| 3 | asyncio.gather()가 뭘 하는지 설명할 수 있나? | ⬜ |
| 4 | Pydantic BaseModel을 빈 파일에서 정의할 수 있나? | ⬜ |
| 5 | Field()로 제약조건을 설정할 수 있나? | ⬜ |
| 6 | Create vs Response 모델을 왜 분리하는지 설명할 수 있나? | ⬜ |
| 7 | 배치고 코드에서 Pydantic 모델을 찾아서 읽을 수 있나? | ⬜ |

> 7개 중 5개 이상 ✅면 Phase 4(SQL)로!
> 🎉 여기까지 오면 FastAPI 코드의 대부분이 읽힌다!
