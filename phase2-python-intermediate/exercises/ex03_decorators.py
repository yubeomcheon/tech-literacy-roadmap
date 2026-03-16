"""
Phase 2 - Exercise 03: 데코레이터
==================================
함수를 감싸서 기능을 추가하는 데코레이터를 직접 구현
"""
import time
import functools

# 문제 1: 기본 데코레이터 - 실행 전후에 로그 출력
def log_call(func):
    """
    @log_call
    def greet(name): return f"Hi {name}"
    greet("Eric") -> 호출 전: ">>> greet 호출" 출력, 호출 후: "<<< greet 완료" 출력
    힌트: functools.wraps(func) 사용
    """
    # TODO
    pass

# 문제 2: 실행시간 측정 데코레이터
def timer(func):
    """
    @timer
    def slow(): time.sleep(0.1); return "done"
    slow() -> "done" 반환 + "[slow] 0.10초 소요" 출력
    """
    # TODO
    pass

# 문제 3: 인자 있는 데코레이터
def retry(max_attempts: int = 3, delay: float = 0):
    """
    @retry(max_attempts=3, delay=0.1)
    def flaky(): ...
    실패 시 max_attempts까지 재시도. delay초 대기 후 재시도.
    모든 시도 실패 시 마지막 예외 발생
    """
    # TODO (힌트: 데코레이터를 반환하는 함수 = 3중 중첩)
    pass

# 문제 4: 결과 캐싱 데코레이터
def cache(func):
    """
    @cache
    def expensive(n): time.sleep(1); return n * 2
    expensive(5) -> 느림 (1초), expensive(5) -> 빠름 (캐시)
    추가: expensive.cache_clear() 호출 시 캐시 초기화
    """
    # TODO
    pass

# 문제 5: 타입 체크 데코레이터 (도전)
def validate_types(**expected_types):
    """
    @validate_types(name=str, age=int)
    def register(name, age): return f"{name}({age})"
    register("Eric", 30) -> OK
    register("Eric", "30") -> TypeError("age는 int여야 합니다, str이 전달됨")
    """
    # TODO
    pass

if __name__ == "__main__":
    print("=== Exercise 03: 데코레이터 테스트 ===")
    
    @log_call
    def greet(name): return f"Hi {name}"
    try:
        assert greet("Eric") == "Hi Eric"
        assert greet.__name__ == "greet"  # functools.wraps 확인
        print("1. log_call ✅")
    except: print("1. log_call ❌")

    @timer
    def quick(): return 42
    try:
        assert quick() == 42
        print("2. timer ✅")
    except: print("2. timer ❌")

    try:
        attempt = [0]
        @retry(max_attempts=3, delay=0)
        def flaky():
            attempt[0] += 1
            if attempt[0] < 3: raise ConnectionError("fail")
            return "ok"
        assert flaky() == "ok" and attempt[0] == 3
        print("3. retry ✅")
    except: print("3. retry ❌")

    try:
        call_count = [0]
        @cache
        def compute(n):
            call_count[0] += 1
            return n * 2
        assert compute(5) == 10 and compute(5) == 10
        assert call_count[0] == 1  # 두 번째는 캐시
        print("4. cache ✅")
    except: print("4. cache ❌")

    try:
        @validate_types(name=str, age=int)
        def register(name, age): return f"{name}({age})"
        assert register("Eric", 30) == "Eric(30)"
        try: register("Eric", "30"); print("5. validate_types ❌")
        except TypeError: print("5. validate_types ✅")
    except: print("5. validate_types ❌")
