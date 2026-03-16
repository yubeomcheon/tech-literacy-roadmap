"""
Phase 2 - Exercise 02: 클로저 (Closures)
==========================================
외부 함수의 변수를 "기억"하는 내부 함수를 연습
"""

# 문제 1: 카운터 만들기
def make_counter(start: int = 0):
    """
    호출할 때마다 1씩 증가하는 카운터 함수를 반환
    counter = make_counter(10)
    counter() -> 10, counter() -> 11, counter() -> 12
    힌트: nonlocal 키워드 필요
    """
    # TODO
    pass

# 문제 2: 이력 추적기
def make_tracker():
    """
    값을 추가하고 이력을 조회하는 함수 2개를 반환
    add, get_history = make_tracker()
    add("서울"), add("경기"), add("서울")
    get_history() -> ["서울", "경기", "서울"]
    """
    # TODO
    pass

# 문제 3: 평균 계산기
def make_running_average():
    """
    호출할 때마다 누적 평균을 반환
    avg = make_running_average()
    avg(10) -> 10.0, avg(20) -> 15.0, avg(30) -> 20.0
    """
    # TODO
    pass

# 문제 4: 제한된 호출
def make_limited_func(func, max_calls: int):
    """
    최대 max_calls번만 호출 가능한 함수를 반환
    초과 시 RuntimeError("호출 횟수 초과") 발생
    limited_print = make_limited_func(print, 3)
    limited_print("1") -> OK, limited_print("2") -> OK, limited_print("3") -> OK
    limited_print("4") -> RuntimeError!
    """
    # TODO
    pass

# 문제 5: 캐시(메모이제이션)
def make_cached_func(func):
    """
    동일한 인자로 호출하면 캐시된 결과를 반환하는 함수
    cached_add = make_cached_func(lambda a, b: a + b)
    cached_add(1, 2) -> 3 (계산)
    cached_add(1, 2) -> 3 (캐시에서 반환, 재계산 안 함)
    반환: (wrapped_func, get_cache_info) 튜플
    get_cache_info() -> {"hits": int, "misses": int, "cache_size": int}
    """
    # TODO
    pass

if __name__ == "__main__":
    print("=== Exercise 02: 클로저 테스트 ===")
    try:
        c = make_counter(10)
        assert c() == 10 and c() == 11 and c() == 12
        print("1. make_counter ✅")
    except: print("1. make_counter ❌")
    try:
        add, hist = make_tracker()
        add("A"); add("B"); add("A")
        assert hist() == ["A", "B", "A"]
        print("2. make_tracker ✅")
    except: print("2. make_tracker ❌")
    try:
        avg = make_running_average()
        assert avg(10) == 10.0 and avg(20) == 15.0 and avg(30) == 20.0
        print("3. make_running_average ✅")
    except: print("3. make_running_average ❌")
    try:
        calls = []
        lf = make_limited_func(lambda x: calls.append(x), 2)
        lf("a"); lf("b")
        try: lf("c"); print("4. make_limited_func ❌ (에러 안남)")
        except RuntimeError: print("4. make_limited_func ✅")
    except: print("4. make_limited_func ❌")
    try:
        count = [0]
        def slow_add(a, b): count[0] += 1; return a + b
        cached, info = make_cached_func(slow_add)
        assert cached(1, 2) == 3 and cached(1, 2) == 3
        assert info()["hits"] == 1 and info()["misses"] == 1
        print("5. make_cached_func ✅")
    except: print("5. make_cached_func ❌")
