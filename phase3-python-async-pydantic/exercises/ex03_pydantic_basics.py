"""
Phase 3 - Exercise 03: Pydantic 기초
======================================
pip install pydantic (이미 설치되어 있을 수 있음)
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

# 문제 1: 기본 모델 정의
class DriverBase(BaseModel):
    """
    드라이버 기본 정보
    - name: 필수, 2글자 이상
    - phone: 필수, 11글자 고정
    - region: 필수
    - rating: 선택, 기본값 0.0, 0~5 범위
    - is_active: 선택, 기본값 True
    
    힌트: Field(min_length=2), Field(ge=0, le=5) 등
    """
    # TODO
    pass

# 문제 2: 상속으로 요청/응답 분리
class DriverCreate(DriverBase):
    """드라이버 생성 요청. DriverBase와 동일"""
    pass

class DriverResponse(DriverBase):
    """
    드라이버 응답 모델
    추가 필드: id(int), created_at(datetime)
    
    Config: from_attributes = True (ORM 모드)
    """
    # TODO
    pass

class DriverUpdate(BaseModel):
    """
    드라이버 수정 요청. 모든 필드가 Optional
    phone만 보내면 phone만 수정, region만 보내면 region만 수정
    """
    # TODO
    pass

# 문제 3: 중첩 모델
class Address(BaseModel):
    """city: str, district: str, detail: Optional[str]"""
    # TODO
    pass

class PartnerCompany(BaseModel):
    """
    company_name: str (2글자 이상)
    contact_phone: str
    address: Address (중첩 모델!)
    driver_count: int (기본값 0, 0 이상)
    """
    # TODO
    pass

# 문제 4: 모델 메서드 활용
class VacancyInfo(BaseModel):
    """
    공석 정보
    - title: str
    - region: str
    - date: str (YYYY-MM-DD 형식)
    - slots: int (1 이상)
    - filled: int (기본값 0, 0 이상)
    
    메서드:
    - remaining() → 남은 자리 수
    - is_full() → 다 찼는지 bool
    - fill(count=1) → filled 증가. 초과하면 ValueError
    """
    # TODO
    pass

# 문제 5: model_dump, model_validate (도전)
def demonstrate_pydantic_features():
    """
    아래 기능들을 시연하는 함수:
    1. model_dump() — 모델을 딕셔너리로 변환
    2. model_dump(exclude={"field"}) — 특정 필드 제외
    3. model_validate(dict) — 딕셔너리에서 모델 생성 (검증 포함)
    4. model_dump_json() — JSON 문자열로 변환
    
    반환: 시연 결과를 담은 딕셔너리
    """
    # TODO
    pass

if __name__ == "__main__":
    print("=== Exercise 03: Pydantic 기초 테스트 ===\n")
    
    print("📌 문제 1: DriverBase")
    try:
        d = DriverBase(name="김철수", phone="01012345678", region="서울")
        assert d.rating == 0.0 and d.is_active == True
        try: DriverBase(name="김", phone="01012345678", region="서울")  # 1글자
        except: pass
        else: assert False, "2글자 미만 통과됨"
        print("   ✅ 통과!")
    except Exception as e: print(f"   ❌ {e}")
    
    print("\n📌 문제 2: 요청/응답 분리")
    try:
        create = DriverCreate(name="김철수", phone="01012345678", region="서울")
        resp = DriverResponse(id=1, name="김철수", phone="01012345678", region="서울", created_at=datetime.now())
        update = DriverUpdate(phone="01099998888")
        assert update.phone == "01099998888"
        assert update.name is None  # Optional이니까
        print("   ✅ 통과!")
    except Exception as e: print(f"   ❌ {e}")
    
    print("\n📌 문제 3: 중첩 모델")
    try:
        p = PartnerCompany(
            company_name="A물류",
            contact_phone="0212345678",
            address={"city": "서울", "district": "강남구"},
        )
        assert p.address.city == "서울"
        print("   ✅ 통과!")
    except Exception as e: print(f"   ❌ {e}")
    
    print("\n📌 문제 4: VacancyInfo")
    try:
        v = VacancyInfo(title="서울 배차", region="서울", date="2026-03-20", slots=5)
        assert v.remaining() == 5
        v.fill(3)
        assert v.remaining() == 2 and not v.is_full()
        v.fill(2)
        assert v.is_full()
        try: v.fill(1)
        except ValueError: pass
        else: assert False, "초과인데 에러 안남"
        print("   ✅ 통과!")
    except Exception as e: print(f"   ❌ {e}")
    
    print("\n📌 문제 5: Pydantic 기능 시연")
    try:
        result = demonstrate_pydantic_features()
        assert result is not None
        print("   ✅ 통과!")
    except Exception as e: print(f"   ❌ {e}")
