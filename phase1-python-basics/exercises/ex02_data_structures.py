"""
Phase 1 - Exercise 02: 데이터 구조 & 컴프리헨션
================================================
리스트/딕셔너리 컴프리헨션과 데이터 처리 연습

💡 컴프리헨션 기본 패턴:
   [표현식 for 변수 in 반복가능 if 조건]
   {키: 값 for 변수 in 반복가능 if 조건}
"""


# ============================================================
# 문제 1: 리스트 컴프리헨션 기초
# ============================================================
def get_active_driver_names(drivers: list) -> list:
    """
    활성 드라이버의 이름만 추출하는 함수 (한 줄로!)
    
    매개변수:
    - drivers: [{"name": str, "status": str}, ...]
    
    반환: 활성 드라이버 이름 리스트
    
    예시:
    drivers = [
        {"name": "김철수", "status": "active"},
        {"name": "이영희", "status": "inactive"},
        {"name": "박민수", "status": "active"},
    ]
    → ["김철수", "박민수"]
    
    💡 힌트: 리스트 컴프리헨션 한 줄로 가능!
    """
    # TODO: 한 줄로 구현하세요
    pass


# ============================================================
# 문제 2: 딕셔너리 컴프리헨션
# ============================================================
def create_region_mapping(drivers: list) -> dict:
    """
    지역별 드라이버 목록을 딕셔너리로 만드는 함수
    
    매개변수:
    - drivers: [{"name": str, "region": str}, ...]
    
    반환: {지역: [이름1, 이름2, ...]} 형태의 딕셔너리
    
    예시:
    drivers = [
        {"name": "김철수", "region": "서울"},
        {"name": "이영희", "region": "경기"},
        {"name": "박민수", "region": "서울"},
        {"name": "최지우", "region": "경기"},
    ]
    → {"서울": ["김철수", "박민수"], "경기": ["이영희", "최지우"]}
    
    💡 힌트: 이건 컴프리헨션만으로는 좀 어렵다.
       빈 딕셔너리를 만들고 for문으로 채우거나, setdefault()를 활용해보자.
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 문제 3: 중첩 컴프리헨션
# ============================================================
def flatten_partner_drivers(partners: list) -> list:
    """
    파트너사별 드라이버 목록을 하나의 평면 리스트로 변환
    
    매개변수:
    - partners: [{"company": str, "drivers": [str, ...]}, ...]
    
    반환: 모든 드라이버 이름의 평면 리스트 (중복 제거, 정렬)
    
    예시:
    partners = [
        {"company": "A물류", "drivers": ["김철수", "이영희"]},
        {"company": "B택배", "drivers": ["박민수", "김철수"]},
        {"company": "C운송", "drivers": ["최지우"]},
    ]
    → ["김철수", "박민수", "이영희", "최지우"]
    
    💡 힌트: 중첩 컴프리헨션 → [x for partner in partners for x in partner["drivers"]]
       그 다음 set()으로 중복 제거, sorted()로 정렬
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 문제 4: 딕셔너리 변환
# ============================================================
def transform_driver_data(raw_data: list) -> list:
    """
    원시 데이터를 정제된 형태로 변환
    
    매개변수:
    - raw_data: [("이름", "전화번호", "지역", "상태"), ...]
    
    반환: [{"name": str, "phone": str, "region": str, "status": str, "is_active": bool}, ...]
    
    규칙:
    - phone에서 하이픈(-) 제거
    - is_active는 status가 "active"이면 True, 아니면 False
    
    예시:
    raw_data = [
        ("김철수", "010-1234-5678", "서울", "active"),
        ("이영희", "010-9876-5432", "경기", "inactive"),
    ]
    → [
        {"name": "김철수", "phone": "01012345678", "region": "서울", "status": "active", "is_active": True},
        {"name": "이영희", "phone": "01098765432", "region": "경기", "status": "inactive", "is_active": False},
    ]
    """
    # TODO: 리스트 컴프리헨션으로 구현해보세요
    pass


# ============================================================
# 문제 5: 종합 — 데이터 파이프라인
# ============================================================
def generate_region_report(drivers: list) -> dict:
    """
    지역별 보고서를 생성하는 함수
    
    매개변수:
    - drivers: [{"name": str, "region": str, "status": str, "rating": float}, ...]
    
    반환: {
        지역: {
            "total": 전체 수,
            "active": 활성 수,
            "avg_rating": 평균 평점 (소수점 1자리),
            "top_driver": 해당 지역 최고 평점 드라이버 이름
        }
    }
    
    예시:
    drivers = [
        {"name": "김철수", "region": "서울", "status": "active", "rating": 4.5},
        {"name": "이영희", "region": "서울", "status": "inactive", "rating": 3.8},
        {"name": "박민수", "region": "경기", "status": "active", "rating": 4.9},
        {"name": "최지우", "region": "서울", "status": "active", "rating": 4.2},
    ]
    → {
        "서울": {"total": 3, "active": 2, "avg_rating": 4.2, "top_driver": "김철수"},
        "경기": {"total": 1, "active": 1, "avg_rating": 4.9, "top_driver": "박민수"},
    }
    
    💡 힌트: 먼저 지역별로 그룹핑하고, 각 그룹에서 통계를 계산하는 순서로 접근
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 테스트 코드
# ============================================================
if __name__ == "__main__":
    print("=" * 50)
    print("Exercise 02: 데이터 구조 & 컴프리헨션 테스트")
    print("=" * 50)
    
    # 문제 1 테스트
    print("\n📌 문제 1: get_active_driver_names")
    try:
        drivers = [
            {"name": "김철수", "status": "active"},
            {"name": "이영희", "status": "inactive"},
            {"name": "박민수", "status": "active"},
        ]
        assert get_active_driver_names(drivers) == ["김철수", "박민수"]
        assert get_active_driver_names([]) == []
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    # 문제 2 테스트
    print("\n📌 문제 2: create_region_mapping")
    try:
        drivers = [
            {"name": "김철수", "region": "서울"},
            {"name": "이영희", "region": "경기"},
            {"name": "박민수", "region": "서울"},
        ]
        result = create_region_mapping(drivers)
        assert result == {"서울": ["김철수", "박민수"], "경기": ["이영희"]}, f"Got: {result}"
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    # 문제 3 테스트
    print("\n📌 문제 3: flatten_partner_drivers")
    try:
        partners = [
            {"company": "A물류", "drivers": ["김철수", "이영희"]},
            {"company": "B택배", "drivers": ["박민수", "김철수"]},
            {"company": "C운송", "drivers": ["최지우"]},
        ]
        result = flatten_partner_drivers(partners)
        assert result == ["김철수", "박민수", "이영희", "최지우"], f"Got: {result}"
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    # 문제 4 테스트
    print("\n📌 문제 4: transform_driver_data")
    try:
        raw = [("김철수", "010-1234-5678", "서울", "active")]
        result = transform_driver_data(raw)
        assert result[0]["phone"] == "01012345678"
        assert result[0]["is_active"] == True
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    # 문제 5 테스트
    print("\n📌 문제 5: generate_region_report")
    try:
        drivers = [
            {"name": "김철수", "region": "서울", "status": "active", "rating": 4.5},
            {"name": "이영희", "region": "서울", "status": "inactive", "rating": 3.8},
            {"name": "박민수", "region": "경기", "status": "active", "rating": 4.9},
            {"name": "최지우", "region": "서울", "status": "active", "rating": 4.2},
        ]
        result = generate_region_report(drivers)
        assert result["서울"]["total"] == 3
        assert result["서울"]["active"] == 2
        assert result["서울"]["avg_rating"] == 4.2
        assert result["서울"]["top_driver"] == "김철수"
        assert result["경기"]["top_driver"] == "박민수"
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    print("\n" + "=" * 50)
