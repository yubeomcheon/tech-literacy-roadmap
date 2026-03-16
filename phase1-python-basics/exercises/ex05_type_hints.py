"""
Phase 1 - Exercise 05: 타입 힌트
=================================
Python 타입 힌트를 연습합니다.
FastAPI는 타입 힌트를 기반으로 자동 검증과 문서화를 하기 때문에 필수!

💡 핵심 타입들:
   int, str, float, bool               — 기본 타입
   List[str], Dict[str, int]            — 컬렉션
   Optional[str] = Union[str, None]     — None 가능
   Tuple[str, int]                      — 고정 길이 튜플
   Callable[[int, str], bool]           — 함수 타입
"""

from typing import List, Dict, Optional, Tuple, Union, Callable


# ============================================================
# 문제 1: 기본 타입 힌트 추가
# ============================================================
# 아래 함수들에 적절한 타입 힌트를 추가하세요.
# 함수 동작은 이미 구현되어 있음. 타입만 추가!

# TODO: 매개변수와 반환값에 타입 힌트를 추가하세요
def format_driver_name(first_name, last_name, include_title=False):
    """
    예시: format_driver_name("철수", "김") → "김철수"
    예시: format_driver_name("철수", "김", True) → "김철수 기사님"
    """
    full = f"{last_name}{first_name}"
    if include_title:
        return f"{full} 기사님"
    return full


# TODO: 타입 힌트 추가
def calculate_completion_rate(completed, total):
    """
    완료율 계산. total이 0이면 None 반환.
    예시: calculate_completion_rate(8, 10) → 0.8
    예시: calculate_completion_rate(0, 0) → None
    """
    if total == 0:
        return None
    return completed / total


# TODO: 타입 힌트 추가
def get_driver_regions(drivers):
    """
    드라이버 딕셔너리 리스트에서 지역명만 추출
    예시: get_driver_regions([{"name": "김", "region": "서울"}]) → ["서울"]
    """
    return [d["region"] for d in drivers]


# ============================================================
# 문제 2: 복잡한 타입 힌트
# ============================================================
# 아래 함수의 타입 힌트를 완성하세요.

# TODO: 정확한 타입 힌트를 작성하세요
def group_drivers_by_status(drivers):
    """
    매개변수: 드라이버 딕셔너리 리스트
    반환: {"active": [이름들], "inactive": [이름들]} 형태
    
    예시:
    입력: [{"name": "김철수", "status": "active"}, {"name": "이영희", "status": "inactive"}]
    출력: {"active": ["김철수"], "inactive": ["이영희"]}
    
    💡 힌트: 반환 타입은 Dict[str, List[str]]
    """
    result = {}
    for d in drivers:
        status = d["status"]
        if status not in result:
            result[status] = []
        result[status].append(d["name"])
    return result


# ============================================================
# 문제 3: 타입 힌트가 있는 함수 구현
# ============================================================
def find_best_driver(
    drivers: List[Dict[str, Union[str, float]]],
    region: Optional[str] = None,
    min_rating: float = 0.0,
) -> Optional[Dict[str, Union[str, float]]]:
    """
    조건에 맞는 최고 평점 드라이버를 찾는 함수
    
    매개변수:
    - drivers: [{"name": str, "region": str, "rating": float}, ...]
    - region: 지역 필터 (None이면 전체에서 검색)
    - min_rating: 최소 평점 필터
    
    반환: 조건에 맞는 드라이버 중 가장 높은 평점의 드라이버 dict
          조건에 맞는 드라이버가 없으면 None
    
    예시:
    drivers = [
        {"name": "김철수", "region": "서울", "rating": 4.5},
        {"name": "이영희", "region": "경기", "rating": 4.8},
        {"name": "박민수", "region": "서울", "rating": 3.9},
    ]
    find_best_driver(drivers, region="서울") → {"name": "김철수", ...}
    find_best_driver(drivers, min_rating=5.0) → None
    """
    # TODO: 여기에 구현하세요 (타입 힌트는 이미 있음, 로직만 구현)
    pass


# ============================================================
# 문제 4: Callable 타입 힌트
# ============================================================
def apply_to_drivers(
    drivers: List[Dict[str, str]],
    filter_fn: Optional[Callable[[Dict[str, str]], bool]] = None,
    transform_fn: Optional[Callable[[Dict[str, str]], str]] = None,
) -> List[str]:
    """
    드라이버 리스트에 필터와 변환을 적용하는 함수
    
    매개변수:
    - drivers: 드라이버 딕셔너리 리스트
    - filter_fn: 필터 함수 (없으면 전체 선택)
    - transform_fn: 변환 함수 (없으면 name 반환)
    
    예시:
    drivers = [
        {"name": "김철수", "status": "active"},
        {"name": "이영희", "status": "inactive"},
    ]
    
    # 필터 + 변환 모두
    apply_to_drivers(drivers, 
        filter_fn=lambda d: d["status"] == "active",
        transform_fn=lambda d: f"{d['name']} (활성)")
    → ["김철수 (활성)"]
    
    # 기본값 사용
    apply_to_drivers(drivers)
    → ["김철수", "이영희"]
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 문제 5: TypedDict 스타일로 구조 정의 (도전)
# ============================================================
# Python 3.8+의 TypedDict를 사용해보세요

from typing import TypedDict


class DriverInfo(TypedDict):
    """
    TODO: 아래 필드들의 타입을 정의하세요
    - name: 문자열
    - phone: 문자열
    - region: 문자열
    - rating: 실수
    - is_active: 불리언
    """
    # TODO: 여기에 필드들을 정의하세요
    pass


class PartnerInfo(TypedDict):
    """
    TODO: 아래 필드들의 타입을 정의하세요
    - company_name: 문자열
    - contact: 문자열
    - drivers: DriverInfo의 리스트
    - total_drivers: 정수
    """
    # TODO: 여기에 필드들을 정의하세요
    pass


def create_partner_summary(partner: PartnerInfo) -> str:
    """
    파트너사 요약 문자열을 생성하는 함수
    
    예시:
    partner = {
        "company_name": "A물류",
        "contact": "010-1111-2222",
        "drivers": [
            {"name": "김철수", "phone": "01012345678", "region": "서울", "rating": 4.5, "is_active": True},
        ],
        "total_drivers": 1,
    }
    → "A물류 (기사 1명, 연락처: 010-1111-2222)"
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 테스트 코드
# ============================================================
if __name__ == "__main__":
    print("=" * 50)
    print("Exercise 05: 타입 힌트 테스트")
    print("=" * 50)
    
    # 문제 1 테스트
    print("\n📌 문제 1: 기본 타입 힌트")
    try:
        assert format_driver_name("철수", "김") == "김철수"
        assert format_driver_name("철수", "김", True) == "김철수 기사님"
        assert calculate_completion_rate(8, 10) == 0.8
        assert calculate_completion_rate(0, 0) is None
        # 타입 힌트가 있는지 확인
        hints = format_driver_name.__annotations__
        assert len(hints) > 0, "format_driver_name에 타입 힌트가 없습니다!"
        hints2 = calculate_completion_rate.__annotations__
        assert len(hints2) > 0, "calculate_completion_rate에 타입 힌트가 없습니다!"
        print("   ✅ 통과! (타입 힌트도 확인됨)")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    # 문제 2 테스트
    print("\n📌 문제 2: 복잡한 타입 힌트")
    try:
        drivers = [
            {"name": "김철수", "status": "active"},
            {"name": "이영희", "status": "inactive"},
            {"name": "박민수", "status": "active"},
        ]
        result = group_drivers_by_status(drivers)
        assert result == {"active": ["김철수", "박민수"], "inactive": ["이영희"]}
        hints = group_drivers_by_status.__annotations__
        assert len(hints) > 0, "타입 힌트가 없습니다!"
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    # 문제 3 테스트
    print("\n📌 문제 3: find_best_driver")
    try:
        drivers = [
            {"name": "김철수", "region": "서울", "rating": 4.5},
            {"name": "이영희", "region": "경기", "rating": 4.8},
            {"name": "박민수", "region": "서울", "rating": 3.9},
        ]
        result = find_best_driver(drivers, region="서울")
        assert result["name"] == "김철수"
        assert find_best_driver(drivers, min_rating=5.0) is None
        assert find_best_driver(drivers)["name"] == "이영희"
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    # 문제 4 테스트
    print("\n📌 문제 4: apply_to_drivers")
    try:
        drivers = [
            {"name": "김철수", "status": "active"},
            {"name": "이영희", "status": "inactive"},
        ]
        result = apply_to_drivers(drivers,
            filter_fn=lambda d: d["status"] == "active",
            transform_fn=lambda d: f"{d['name']} (활성)")
        assert result == ["김철수 (활성)"]
        
        result2 = apply_to_drivers(drivers)
        assert result2 == ["김철수", "이영희"]
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    # 문제 5 테스트
    print("\n📌 문제 5: TypedDict & create_partner_summary")
    try:
        partner: PartnerInfo = {
            "company_name": "A물류",
            "contact": "010-1111-2222",
            "drivers": [
                {"name": "김철수", "phone": "01012345678", "region": "서울", "rating": 4.5, "is_active": True},
            ],
            "total_drivers": 1,
        }
        result = create_partner_summary(partner)
        assert "A물류" in result
        assert "1명" in result or "1" in result
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    print("\n" + "=" * 50)
