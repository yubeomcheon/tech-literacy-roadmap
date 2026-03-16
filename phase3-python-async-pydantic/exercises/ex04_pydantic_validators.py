"""
Phase 3 - Exercise 04: Pydantic 검증(Validators)
===================================================
커스텀 검증 로직을 추가하는 연습
"""
from pydantic import BaseModel, Field, field_validator, model_validator
from typing import Optional
from datetime import date

# 문제 1: field_validator로 전화번호 검증
class PhoneValidation(BaseModel):
    """
    phone 필드에 field_validator 적용:
    - 하이픈 제거
    - 010으로 시작
    - 11자리
    - 숫자만
    잘못되면 ValueError
    """
    phone: str
    # TODO: @field_validator("phone") 추가
    pass

# 문제 2: 날짜 범위 검증
class DateRange(BaseModel):
    """
    start_date, end_date 검증:
    - end_date >= start_date (model_validator 사용)
    - 과거 날짜 불가 (field_validator 사용)
    """
    start_date: date
    end_date: date
    # TODO
    pass

# 문제 3: 비밀번호 검증 (복합 조건)
class UserCreate(BaseModel):
    """
    username: 3~20자, 영문소문자+숫자+언더스코어만
    password: 8자 이상, 대문자+소문자+숫자 각 1개 이상 포함
    password_confirm: password와 일치해야 함
    """
    username: str
    password: str
    password_confirm: str
    # TODO
    pass

# 문제 4: 배치고 실전 - 배차 요청 검증
class AssignmentRequest(BaseModel):
    """
    driver_id: 양의 정수
    partner_id: 양의 정수
    date: 오늘 이후 날짜
    start_hour: 0~23
    end_hour: 0~23, start_hour보다 커야 함
    note: 선택, 200자 이하
    """
    driver_id: int
    partner_id: int
    date: date  
    start_hour: int
    end_hour: int
    note: Optional[str] = None
    # TODO
    pass

# 문제 5: 조건부 필수 필드 (도전)
class NotificationSetting(BaseModel):
    """
    channel: "email" | "sms" | "push"
    - channel이 "email"이면 email 필수
    - channel이 "sms"면 phone 필수  
    - channel이 "push"면 device_token 필수
    model_validator로 검증
    """
    channel: str
    email: Optional[str] = None
    phone: Optional[str] = None
    device_token: Optional[str] = None
    # TODO
    pass

if __name__ == "__main__":
    print("=== Exercise 04: Pydantic Validators 테스트 ===\n")
    try:
        p = PhoneValidation(phone="010-1234-5678")
        assert p.phone == "01012345678"
        print("1. PhoneValidation ✅")
    except Exception as e: print(f"1. ❌ {e}")
    try:
        from datetime import timedelta
        today = date.today()
        dr = DateRange(start_date=today, end_date=today + timedelta(days=7))
        try: DateRange(start_date=today, end_date=today - timedelta(days=1))
        except: pass
        else: assert False
        print("2. DateRange ✅")
    except Exception as e: print(f"2. ❌ {e}")
    try:
        u = UserCreate(username="eric_kim", password="Hello123", password_confirm="Hello123")
        try: UserCreate(username="eric_kim", password="hello", password_confirm="hello")
        except: pass
        else: assert False
        print("3. UserCreate ✅")
    except Exception as e: print(f"3. ❌ {e}")
    try:
        from datetime import timedelta
        a = AssignmentRequest(driver_id=1, partner_id=1, date=date.today() + timedelta(1), start_hour=9, end_hour=18)
        try: AssignmentRequest(driver_id=1, partner_id=1, date=date.today() + timedelta(1), start_hour=18, end_hour=9)
        except: pass
        else: assert False
        print("4. AssignmentRequest ✅")
    except Exception as e: print(f"4. ❌ {e}")
    try:
        n = NotificationSetting(channel="email", email="a@b.com")
        try: NotificationSetting(channel="email")
        except: pass
        else: assert False
        print("5. NotificationSetting ✅")
    except Exception as e: print(f"5. ❌ {e}")
