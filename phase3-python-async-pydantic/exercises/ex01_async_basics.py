"""
Phase 3 - Exercise 01: async/await 기초
=========================================
비동기 프로그래밍의 기본 개념을 연습
실행: python ex01_async_basics.py
"""
import asyncio
import time

# 문제 1: 첫 번째 async 함수
async def greet_after(name: str, delay: float) -> str:
    """
    delay초 후에 인사 메시지를 반환하는 비동기 함수
    await asyncio.sleep()을 사용 (time.sleep 아님!)
    반환: f"안녕, {name}!"
    """
    # TODO
    pass

# 문제 2: 순차 vs 동시 실행 비교
async def fetch_data(source: str, delay: float) -> dict:
    """가짜 API 호출 시뮬레이션 (delay초 후 결과 반환)"""
    await asyncio.sleep(delay)
    return {"source": source, "data": f"{source}의 데이터"}

async def sequential_fetch() -> tuple:
    """
    3개 API를 순차적으로 호출 (하나 끝나면 다음)
    반환: (결과 리스트, 소요시간)
    """
    # TODO: fetch_data를 3번 순차 호출
    # ("서버A", 1.0), ("서버B", 1.0), ("서버C", 1.0)
    pass

async def concurrent_fetch() -> tuple:
    """
    3개 API를 동시에 호출 (asyncio.gather 사용)
    반환: (결과 리스트, 소요시간)
    """
    # TODO: asyncio.gather로 3개 동시 호출
    pass

# 문제 3: await 빼먹으면 어떻게 되는지 체험
async def demonstrate_missing_await():
    """
    greet_after를 await 없이 호출하면 어떻게 되는지 보여주는 함수
    반환: (await_result, no_await_result)
    - await_result: await greet_after("Eric", 0)의 결과 → 문자열
    - no_await_result: greet_after("Eric", 0)의 결과 → 코루틴 객체!
    """
    # TODO
    pass

# 문제 4: 에러 핸들링
async def safe_fetch(url: str, timeout: float = 2.0) -> dict:
    """
    타임아웃이 있는 안전한 비동기 fetch
    - asyncio.wait_for로 timeout 설정
    - 타임아웃 시 {"error": "timeout", "url": url} 반환
    - 기타 에러 시 {"error": str(에러), "url": url} 반환
    - 성공 시 {"data": f"{url} 응답", "url": url} 반환
    """
    async def _fetch():
        await asyncio.sleep(1.0)  # 가짜 네트워크 지연
        return f"{url} 응답"
    # TODO
    pass

# 문제 5: 실전 패턴 - 배치 처리
async def process_batch(items: list, processor, max_concurrent: int = 3) -> list:
    """
    아이템들을 max_concurrent개씩 동시에 처리
    
    processor: async 함수 (아이템 하나를 받아서 결과 반환)
    
    예시: 아이템 10개, max_concurrent=3이면
    → 3개씩 3번 + 1개 1번 = 총 4라운드로 처리
    
    반환: 모든 결과 리스트 (순서 유지)
    
    힌트: 리스트를 max_concurrent 크기로 chunking하고 각 chunk를 gather
    """
    # TODO
    pass

if __name__ == "__main__":
    print("=== Exercise 01: async/await 기초 테스트 ===\n")
    
    print("📌 문제 1: greet_after")
    try:
        result = asyncio.run(greet_after("Eric", 0.1))
        assert result == "안녕, Eric!", f"Got: {result}"
        print("   ✅ 통과!\n")
    except Exception as e: print(f"   ❌ {e}\n")
    
    print("📌 문제 2: 순차 vs 동시 실행")
    try:
        seq_results, seq_time = asyncio.run(sequential_fetch())
        con_results, con_time = asyncio.run(concurrent_fetch())
        assert len(seq_results) == 3 and len(con_results) == 3
        print(f"   순차: {seq_time:.1f}초, 동시: {con_time:.1f}초")
        assert con_time < seq_time, "동시 실행이 더 빨라야 함!"
        print("   ✅ 통과!\n")
    except Exception as e: print(f"   ❌ {e}\n")
    
    print("📌 문제 3: await 빠트리면?")
    try:
        a, b = asyncio.run(demonstrate_missing_await())
        assert isinstance(a, str), "await 결과는 문자열이어야 함"
        assert not isinstance(b, str), "await 없는 결과는 코루틴이어야 함"
        print(f"   await O: {type(a).__name__} = {a}")
        print(f"   await X: {type(b).__name__}")
        print("   ✅ 통과!\n")
    except Exception as e: print(f"   ❌ {e}\n")
    
    print("📌 문제 4: safe_fetch")
    try:
        ok = asyncio.run(safe_fetch("https://api.test.com", timeout=3.0))
        assert "data" in ok
        timeout = asyncio.run(safe_fetch("https://slow.test.com", timeout=0.5))
        assert timeout.get("error") == "timeout"
        print("   ✅ 통과!\n")
    except Exception as e: print(f"   ❌ {e}\n")
    
    print("📌 문제 5: process_batch")
    try:
        async def double(x):
            await asyncio.sleep(0.1)
            return x * 2
        results = asyncio.run(process_batch([1,2,3,4,5], double, max_concurrent=2))
        assert results == [2,4,6,8,10], f"Got: {results}"
        print("   ✅ 통과!")
    except Exception as e: print(f"   ❌ {e}")
