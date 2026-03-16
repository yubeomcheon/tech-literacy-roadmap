"""
Phase 3 - Exercise 02: asyncio.gather 심화
=============================================
동시성 패턴을 연습합니다
"""
import asyncio
import random

# 문제 1: gather로 여러 API 동시 호출 + 결과 합치기
async def fetch_dashboard_data() -> dict:
    """
    3개 API를 동시에 호출하고 결과를 합쳐서 대시보드 데이터 생성
    
    호출할 API (시뮬레이션):
    - get_driver_count() → {"drivers": 42} (0.5초)
    - get_vacancy_count() → {"vacancies": 7} (0.3초)
    - get_partner_count() → {"partners": 12} (0.4초)
    
    반환: {"drivers": 42, "vacancies": 7, "partners": 12, "fetch_time": float}
    """
    async def get_driver_count():
        await asyncio.sleep(0.5); return {"drivers": 42}
    async def get_vacancy_count():
        await asyncio.sleep(0.3); return {"vacancies": 7}
    async def get_partner_count():
        await asyncio.sleep(0.4); return {"partners": 12}
    # TODO: gather로 동시 호출하고 결과 합치기
    pass

# 문제 2: gather에서 에러 처리
async def safe_gather(*coroutines) -> list:
    """
    asyncio.gather와 비슷하지만, 실패한 작업은 None으로 반환
    (return_exceptions=True 활용)
    
    예시:
    results = await safe_gather(ok_task(), fail_task(), ok_task())
    → [결과1, None, 결과3]
    """
    # TODO
    pass

# 문제 3: 진행률 표시 (실전 패턴)
async def process_with_progress(items: list, processor) -> list:
    """
    아이템을 비동기 처리하면서 진행률 출력
    "처리 중... 1/10 완료" 형태로 매 완료 시 출력
    
    힌트: asyncio.as_completed() 사용
    """
    # TODO
    pass

# 문제 4: 타임아웃이 있는 동시 호출
async def fetch_with_fallback(primary_url: str, fallback_url: str, timeout: float = 1.0) -> str:
    """
    primary_url을 먼저 시도하고, timeout 초과 시 fallback_url로
    
    시뮬레이션:
    - primary: 2초 걸림
    - fallback: 0.3초 걸림
    - timeout: 1초
    → primary가 1초 안에 안 오니까 fallback 사용
    """
    # TODO
    pass

# 문제 5: 생산자-소비자 패턴 (도전)
async def producer_consumer():
    """
    asyncio.Queue를 사용한 생산자-소비자 패턴
    
    생산자: 1초마다 데이터 5개를 큐에 넣음
    소비자: 큐에서 데이터를 꺼내서 처리 (0.3초 소요)
    소비자 2개가 동시에 처리
    
    반환: 처리된 결과 리스트
    """
    # TODO
    pass

if __name__ == "__main__":
    print("=== Exercise 02: asyncio.gather 심화 ===\n")
    try:
        result = asyncio.run(fetch_dashboard_data())
        assert result["drivers"] == 42 and result["partners"] == 12
        assert result["fetch_time"] < 0.8  # 동시 실행이니 0.5초 근처
        print(f"1. fetch_dashboard_data ✅ ({result['fetch_time']:.2f}초)")
    except Exception as e: print(f"1. ❌ {e}")
    
    try:
        async def ok(): await asyncio.sleep(0.1); return "ok"
        async def fail(): raise ValueError("boom")
        results = asyncio.run(safe_gather(ok(), fail(), ok()))
        assert results[0] == "ok" and results[1] is None and results[2] == "ok"
        print("2. safe_gather ✅")
    except Exception as e: print(f"2. ❌ {e}")
    
    print("3~5: 직접 실행해서 확인하세요!")
