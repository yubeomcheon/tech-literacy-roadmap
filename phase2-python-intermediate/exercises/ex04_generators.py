"""
Phase 2 - Exercise 04: 제너레이터
===================================
yield를 사용한 지연 평가(lazy evaluation) 연습
"""

# 문제 1: 기본 제너레이터 - 범위 내 짝수만 생성
def even_numbers(start: int, end: int):
    """yield로 start~end 범위의 짝수를 하나씩 생성"""
    # TODO
    pass

# 문제 2: 무한 제너레이터 - ID 생성기
def id_generator(prefix: str = "DRV"):
    """
    "DRV-001", "DRV-002", ... 무한히 생성
    gen = id_generator("DRV")
    next(gen) -> "DRV-001", next(gen) -> "DRV-002"
    """
    # TODO
    pass

# 문제 3: 제너레이터로 파이프라인 구성
def read_lines(lines: list):
    """각 라인을 yield"""
    # TODO
    pass

def filter_empty(lines):
    """빈 줄이 아닌 라인만 yield"""
    # TODO
    pass

def strip_lines(lines):
    """각 라인의 앞뒤 공백 제거하여 yield"""
    # TODO
    pass

# 사용: list(strip_lines(filter_empty(read_lines(data))))

# 문제 4: 제너레이터 표현식 vs 리스트 컴프리헨션
def compare_memory():
    """
    1~1000000 중 짝수의 제곱을 구할 때
    리스트 컴프리헨션 vs 제너레이터 표현식의 차이를 보여주는 함수
    반환: {"list_size": int, "gen_size": int} (sys.getsizeof 결과)
    """
    import sys
    # TODO: list_comp = [x**2 for x in range(...) if ...] 의 메모리
    # TODO: gen_expr = (x**2 for x in range(...) if ...) 의 메모리
    pass

# 문제 5: yield from 사용
def flatten_nested(nested_list):
    """
    중첩 리스트를 평탄화 (재귀적으로)
    list(flatten_nested([1, [2, 3], [4, [5, 6]]])) -> [1, 2, 3, 4, 5, 6]
    힌트: isinstance(item, list)로 리스트인지 확인, yield from으로 재귀
    """
    # TODO
    pass

if __name__ == "__main__":
    print("=== Exercise 04: 제너레이터 테스트 ===")
    try:
        assert list(even_numbers(1, 10)) == [2, 4, 6, 8, 10]
        print("1. even_numbers ✅")
    except: print("1. even_numbers ❌")
    try:
        gen = id_generator("DRV")
        assert next(gen) == "DRV-001" and next(gen) == "DRV-002"
        print("2. id_generator ✅")
    except: print("2. id_generator ❌")
    try:
        data = ["  hello  ", "", "  world  ", "  ", "  python  "]
        result = list(strip_lines(filter_empty(read_lines(data))))
        assert result == ["hello", "world", "python"]
        print("3. pipeline ✅")
    except: print("3. pipeline ❌")
    try:
        result = compare_memory()
        assert result["list_size"] > result["gen_size"]
        print(f"4. memory: list={result['list_size']:,}B vs gen={result['gen_size']:,}B ✅")
    except: print("4. compare_memory ❌")
    try:
        assert list(flatten_nested([1, [2, 3], [4, [5, 6]]])) == [1,2,3,4,5,6]
        print("5. flatten_nested ✅")
    except: print("5. flatten_nested ❌")
