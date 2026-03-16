"""
Phase 1 - Exercise 01: 함수 설계
=================================
직접 풀어보세요! 각 문제의 함수를 구현하면 됩니다.
하단의 테스트 코드가 통과하면 성공!

💡 규칙:
- Google 검색 OK, 하지만 먼저 5분은 직접 생각해보기
- 함수 이름과 docstring을 먼저 읽고 "뭘 해야 하는지" 파악
- 에러가 나면 에러 메시지를 꼼꼼히 읽기 (이것도 공부!)
"""


# ============================================================
# 문제 1: 기본 함수 설계
# ============================================================
def calculate_driver_pay(hours: float, hourly_rate: int = 15000) -> int:
    """
    드라이버의 일당을 계산하는 함수
    
    규칙:
    - 기본: 시간 × 시급
    - 8시간 초과분은 1.5배
    - 결과는 정수(int)로 반환 (소수점 버림)
    
    예시:
    - calculate_driver_pay(8) → 120000
    - calculate_driver_pay(10) → 120000 + 30000*1.5 = 165000
    - calculate_driver_pay(6, 20000) → 120000
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 문제 2: 여러 값 반환
# ============================================================
def analyze_drivers(drivers: list) -> tuple:
    """
    드라이버 목록을 분석하여 통계를 반환하는 함수
    
    매개변수:
    - drivers: 딕셔너리 리스트
      [{"name": "김철수", "region": "서울", "status": "active"}, ...]
    
    반환값: (총원, 활성_수, 비활성_수, 지역_목록) 튜플
    - 총원: 전체 드라이버 수
    - 활성_수: status가 "active"인 드라이버 수
    - 비활성_수: status가 "inactive"인 드라이버 수
    - 지역_목록: 중복 없는 지역 리스트 (정렬됨)
    
    예시:
    drivers = [
        {"name": "김철수", "region": "서울", "status": "active"},
        {"name": "이영희", "region": "경기", "status": "active"},
        {"name": "박민수", "region": "서울", "status": "inactive"},
    ]
    → (3, 2, 1, ["경기", "서울"])
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 문제 3: *args 활용
# ============================================================
def merge_driver_lists(*lists) -> list:
    """
    여러 드라이버 이름 리스트를 하나로 합치는 함수
    
    규칙:
    - 중복 제거
    - 알파벳/가나다 순 정렬
    - 빈 리스트는 무시
    
    예시:
    merge_driver_lists(["김철수", "이영희"], ["박민수", "김철수"], ["최지우"])
    → ["김철수", "박민수", "이영희", "최지우"]
    
    merge_driver_lists() → []
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 문제 4: **kwargs 활용
# ============================================================
def create_driver_profile(name: str, phone: str, **kwargs) -> dict:
    """
    드라이버 프로필 딕셔너리를 생성하는 함수
    
    필수 필드: name, phone (매개변수로 받음)
    선택 필드: kwargs로 받은 모든 것 (region, status, rating 등)
    자동 추가: "created_at" 키에 "2026-03-16" 값 (하드코딩 OK)
    
    규칙:
    - status가 kwargs에 없으면 기본값 "active" 설정
    - phone은 하이픈(-) 제거하고 저장
    
    예시:
    create_driver_profile("김철수", "010-1234-5678", region="서울")
    → {
        "name": "김철수",
        "phone": "01012345678",
        "region": "서울",
        "status": "active",
        "created_at": "2026-03-16"
    }
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 문제 5: 함수를 인자로 전달 (고급)
# ============================================================
def filter_and_transform(items: list, filter_fn, transform_fn) -> list:
    """
    리스트에서 조건에 맞는 항목을 필터링하고 변환하는 함수
    
    매개변수:
    - items: 원본 리스트
    - filter_fn: 필터 함수 (True를 반환하는 항목만 유지)
    - transform_fn: 변환 함수 (필터된 항목에 적용)
    
    예시:
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    result = filter_and_transform(
        numbers,
        lambda x: x % 2 == 0,      # 짝수만
        lambda x: x * 100           # 100 곱하기
    )
    → [200, 400, 600, 800, 1000]
    
    drivers = [
        {"name": "김철수", "rating": 4.5},
        {"name": "이영희", "rating": 3.2},
        {"name": "박민수", "rating": 4.8},
    ]
    result = filter_and_transform(
        drivers,
        lambda d: d["rating"] >= 4.0,    # 평점 4 이상만
        lambda d: d["name"]              # 이름만 추출
    )
    → ["김철수", "박민수"]
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 테스트 코드 — 실행해서 확인!
# ============================================================
if __name__ == "__main__":
    print("=" * 50)
    print("Exercise 01: 함수 설계 테스트")
    print("=" * 50)
    
    # 문제 1 테스트
    print("\n📌 문제 1: calculate_driver_pay")
    try:
        assert calculate_driver_pay(8) == 120000, f"8시간: {calculate_driver_pay(8)} (expected 120000)"
        assert calculate_driver_pay(10) == 165000, f"10시간: {calculate_driver_pay(10)} (expected 165000)"
        assert calculate_driver_pay(6, 20000) == 120000, f"6시간/20000원: {calculate_driver_pay(6, 20000)} (expected 120000)"
        assert calculate_driver_pay(0) == 0, f"0시간: {calculate_driver_pay(0)} (expected 0)"
        print("   ✅ 통과!")
    except AssertionError as e:
        print(f"   ❌ 실패: {e}")
    except Exception as e:
        print(f"   ❌ 에러: {type(e).__name__}: {e}")
    
    # 문제 2 테스트
    print("\n📌 문제 2: analyze_drivers")
    try:
        test_drivers = [
            {"name": "김철수", "region": "서울", "status": "active"},
            {"name": "이영희", "region": "경기", "status": "active"},
            {"name": "박민수", "region": "서울", "status": "inactive"},
        ]
        result = analyze_drivers(test_drivers)
        assert result == (3, 2, 1, ["경기", "서울"]), f"Got: {result}"
        assert analyze_drivers([]) == (0, 0, 0, []), "빈 리스트 실패"
        print("   ✅ 통과!")
    except AssertionError as e:
        print(f"   ❌ 실패: {e}")
    except Exception as e:
        print(f"   ❌ 에러: {type(e).__name__}: {e}")
    
    # 문제 3 테스트
    print("\n📌 문제 3: merge_driver_lists")
    try:
        result = merge_driver_lists(["김철수", "이영희"], ["박민수", "김철수"], ["최지우"])
        assert result == ["김철수", "박민수", "이영희", "최지우"], f"Got: {result}"
        assert merge_driver_lists() == [], "빈 입력 실패"
        assert merge_driver_lists([], ["김철수"]) == ["김철수"], "빈 리스트 포함 실패"
        print("   ✅ 통과!")
    except AssertionError as e:
        print(f"   ❌ 실패: {e}")
    except Exception as e:
        print(f"   ❌ 에러: {type(e).__name__}: {e}")
    
    # 문제 4 테스트
    print("\n📌 문제 4: create_driver_profile")
    try:
        result = create_driver_profile("김철수", "010-1234-5678", region="서울")
        assert result["name"] == "김철수"
        assert result["phone"] == "01012345678", f"phone: {result['phone']}"
        assert result["region"] == "서울"
        assert result["status"] == "active", "기본 status 실패"
        assert "created_at" in result, "created_at 누락"
        
        result2 = create_driver_profile("이영희", "01098765432", status="inactive")
        assert result2["status"] == "inactive", "status 덮어쓰기 실패"
        print("   ✅ 통과!")
    except AssertionError as e:
        print(f"   ❌ 실패: {e}")
    except Exception as e:
        print(f"   ❌ 에러: {type(e).__name__}: {e}")
    
    # 문제 5 테스트
    print("\n📌 문제 5: filter_and_transform")
    try:
        numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        result = filter_and_transform(numbers, lambda x: x % 2 == 0, lambda x: x * 100)
        assert result == [200, 400, 600, 800, 1000], f"Got: {result}"
        
        drivers = [
            {"name": "김철수", "rating": 4.5},
            {"name": "이영희", "rating": 3.2},
            {"name": "박민수", "rating": 4.8},
        ]
        result2 = filter_and_transform(drivers, lambda d: d["rating"] >= 4.0, lambda d: d["name"])
        assert result2 == ["김철수", "박민수"], f"Got: {result2}"
        print("   ✅ 통과!")
    except AssertionError as e:
        print(f"   ❌ 실패: {e}")
    except Exception as e:
        print(f"   ❌ 에러: {type(e).__name__}: {e}")
    
    print("\n" + "=" * 50)
    print("모든 테스트를 통과하면 다음 exercise로!")
    print("=" * 50)
