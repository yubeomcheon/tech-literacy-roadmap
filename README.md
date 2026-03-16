# 🚀 기술 실력 로드맵 — 코드를 읽고 쓰는 창업자

> **For:** Eric | 배치고(BaechiGo) 창업자
> **목표:** Python/SQL을 직접 작성하고, Claude가 짜준 코드를 검증·수정하며, 장애를 직접 추적하는 수준
> **일일 루틴:** 오전 1시간(배치고 개발) + 저녁 1시간(학습) + 주말 3시간(프로젝트)

---

## 📂 프로젝트 구조

```
tech-literacy-roadmap/
├── README.md                          ← 지금 보고 있는 파일
├── phase1-python-basics/              ← Python 기초 탄탄화 (3주)
│   ├── README.md                      ← 학습 가이드 + 과제 설명
│   ├── exercises/                     ← 연습 문제 (직접 풀기)
│   │   ├── ex01_functions.py
│   │   ├── ex02_data_structures.py
│   │   ├── ex03_classes.py
│   │   ├── ex04_exceptions.py
│   │   └── ex05_type_hints.py
│   └── project/                       ← 실습 프로젝트
│       └── driver_manager.py          ← 직접 구현할 파일
├── phase2-python-intermediate/        ← Python 중급 (3주)
│   ├── README.md
│   ├── exercises/
│   │   ├── ex01_first_class.py
│   │   ├── ex02_closures.py
│   │   ├── ex03_decorators.py
│   │   ├── ex04_generators.py
│   │   └── ex05_context_managers.py
│   └── project/
│       ├── decorators.py              ← 실용 데코레이터 3개 구현
│       └── baechigo_analysis.md       ← 배치고 코드 분석 보고서
├── phase3-python-async-pydantic/      ← 비동기 & Pydantic (3주)
│   ├── README.md
│   ├── exercises/
│   │   ├── ex01_async_basics.py
│   │   ├── ex02_asyncio_gather.py
│   │   ├── ex03_pydantic_basics.py
│   │   ├── ex04_pydantic_validators.py
│   │   └── ex05_combined.py
│   └── project/
│       ├── async_processor.py         ← 비동기 데이터 처리기
│       └── schemas.py                 ← 배치고용 Pydantic 모델 5개
└── (phase4~9는 Phase 3 완료 후 추가)
```

---

## 🎯 학습 원칙

1. **코드를 직접 친다** — 보는 것과 치는 것은 차원이 다름
2. **에러를 사랑한다** — 에러가 나야 배운다
3. **배치고 코드가 교과서** — 별도 튜토리얼보다 실제 코드를 읽고 수정하며 학습
4. **Claude에게 "왜?"를 묻는다** — 코피붙임 전에 한 줄씩 "이게 뭘 하는 거지?" 묻기
5. **10분 먼저 시도** — 버그/에러 발생 시 Claude에게 던지기 전 10분간 직접 추적

---

## 📋 진행 방법

### 각 Phase 시작할 때
```bash
# Phase 폴더로 이동
cd phase1-python-basics

# README.md를 먼저 읽기
cat README.md
```

### 연습 문제 풀기
```bash
# exercises 폴더의 파일을 열고 직접 풀기
# 각 파일에 문제와 힌트가 주석으로 들어있음
code exercises/ex01_functions.py

# 실행해서 확인
python exercises/ex01_functions.py
```

### 막힐 때 Claude CLI 활용
```bash
# ✅ 좋은 질문 방법
claude "ex01_functions.py의 3번 문제에서 TypeError가 나는데, 
       내가 여기까지 추적했어: [에러 메시지]. 뭐가 문제야?"

# ❌ 나쁜 질문 방법
claude "3번 문제 답 알려줘"
```

### 프로젝트 리뷰 받기
```bash
# 직접 구현한 후 리뷰 요청
claude "project/driver_manager.py를 README.md의 요구사항 기준으로 리뷰해줘. 
       잘한 점과 개선할 점을 알려줘."
```

---

## ✅ 전체 진행 체크리스트

| Phase | 주제 | 기간 | 상태 |
|-------|------|------|------|
| 1 | Python 기초 탄탄화 | 3주 | ⬜ |
| 2 | Python 중급 | 3주 | ⬜ |
| 3 | Python 비동기 & Pydantic | 3주 | ⬜ |
| 4 | SQL 중고급 | 3주 | ⬜ (추후 추가) |
| 5 | 디버깅 & 에러 추적 | 2주 | ⬜ (추후 추가) |
| 6 | FastAPI 실전 | 3주 | ⬜ (추후 추가) |
| 7 | 인프라 & 보안 & 배포 | 4주 | ⬜ (추후 추가) |
| 8 | 프론트엔드 & 모바일 | 4주 | ⬜ (추후 추가) |
| 9 | 아키텍처 & 확장 | 지속 | ⬜ (추후 추가) |

> Phase를 마칠 때마다 상태를 ✅로 바꾸고 commit!
