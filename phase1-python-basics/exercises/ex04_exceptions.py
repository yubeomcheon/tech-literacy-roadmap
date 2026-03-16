"""
Phase 1 - Exercise 04: 예외처리
================================
try/except, 커스텀 예외, 방어적 프로그래밍을 연습합니다.

💡 핵심 원칙:
   - 예외는 "예상 가능한 비정상 상황"을 처리하는 도구
   - 너무 넓은 except는 버그를 숨긴다 (except Exception: 남발 금지)
   - 커스텀 예외로 "왜 실패했는지" 명확하게 전달
"""


# ============================================================
# 커스텀 예외 정의 (문제에서 사용)
# ============================================================
# TODO: 아래 커스텀 예외 3개를 구현하세요

class InvalidPhoneError(Exception):
    """잘못된 전화번호 형식일 때 발생. message에 어떤 번호가 잘못됐는지 포함"""
    pass

class CapacityExceededError(Exception):
    """용량 초과 시 발생. 현재값과 최대값을 속성으로 가짐"""
    # TODO: __init__에서 current, maximum 속성을 저장하세요
    pass

class DuplicateEntryError(Exception):
    """중복 항목 추가 시도 시 발생. 중복된 키 값을 속성으로 가짐"""
    # TODO: __init__에서 key, value 속성을 저장하세요
    pass


# ============================================================
# 문제 1: 기본 예외처리
# ============================================================
def safe_divide(a, b):
    """
    안전한 나눗셈 함수
    
    규칙:
    - b가 0이면 ZeroDivisionError 대신 None 반환
    - a나 b가 숫자가 아니면 TypeError 대신 적절한 메시지와 함께 ValueError 발생
    - 정상이면 나눗셈 결과 반환 (float)
    
    예시:
    safe_divide(10, 3)    → 3.333...
    safe_divide(10, 0)    → None
    safe_divide("a", 3)   → ValueError("숫자만 입력 가능합니다: a")
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 문제 2: 전화번호 검증
# ============================================================
def validate_phone(phone: str) -> str:
    """
    전화번호를 검증하고 정규화하는 함수
    
    규칙:
    1. None이나 빈 문자열이면 InvalidPhoneError
    2. 하이픈(-) 제거
    3. 숫자만 남겨야 함. 숫자 아닌 문자가 있으면 InvalidPhoneError
    4. 010으로 시작해야 함. 아니면 InvalidPhoneError
    5. 총 11자리여야 함. 아니면 InvalidPhoneError
    6. 정규화된 번호 반환 (예: "01012345678")
    
    예시:
    validate_phone("010-1234-5678") → "01012345678"
    validate_phone("01012345678")   → "01012345678"
    validate_phone("011-1234-5678") → InvalidPhoneError
    validate_phone("")              → InvalidPhoneError
    validate_phone("010-abcd-5678") → InvalidPhoneError
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 문제 3: 여러 예외를 다르게 처리
# ============================================================
def process_driver_data(data: dict) -> dict:
    """
    드라이버 데이터를 처리하는 함수
    
    필수 키: "name", "phone", "region"
    선택 키: "rating" (0.0~5.0 범위)
    
    처리:
    1. 필수 키가 없으면 KeyError를 잡아서 → ValueError("필수 항목 누락: {키이름}")
    2. phone을 validate_phone()으로 검증 → InvalidPhoneError는 그대로 전달
    3. rating이 있으면 float 변환 시도 → 실패하면 ValueError("잘못된 평점: {값}")
    4. rating이 0~5 범위 밖이면 → ValueError("평점 범위 초과: {값}")
    5. 정상이면 정제된 딕셔너리 반환
    
    예시:
    process_driver_data({"name": "김철수", "phone": "010-1234-5678", "region": "서울"})
    → {"name": "김철수", "phone": "01012345678", "region": "서울", "rating": None}
    
    process_driver_data({"name": "김철수", "region": "서울"})
    → ValueError("필수 항목 누락: phone")
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 문제 4: 재시도 로직
# ============================================================
def retry_operation(func, max_retries: int = 3, allowed_exceptions: tuple = (Exception,)):
    """
    실패 시 재시도하는 함수
    
    매개변수:
    - func: 실행할 함수 (인자 없음)
    - max_retries: 최대 재시도 횟수
    - allowed_exceptions: 재시도할 예외 종류 (튜플)
    
    동작:
    1. func()를 실행
    2. allowed_exceptions에 해당하는 예외가 나면 재시도
    3. max_retries 초과하면 마지막 예외를 발생시킴
    4. allowed_exceptions에 해당하지 않는 예외는 즉시 발생
    5. 성공하면 결과 반환
    
    반환: (결과, 시도_횟수) 튜플
    
    예시:
    count = 0
    def flaky():
        nonlocal count
        count += 1
        if count < 3:
            raise ConnectionError("네트워크 오류")
        return "성공!"
    
    result, attempts = retry_operation(flaky, max_retries=5, 
                                        allowed_exceptions=(ConnectionError,))
    # result = "성공!", attempts = 3
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 문제 5: 안전한 배치 처리
# ============================================================
def safe_batch_process(items: list, processor) -> dict:
    """
    여러 아이템을 안전하게 일괄 처리하는 함수
    
    매개변수:
    - items: 처리할 아이템 리스트
    - processor: 각 아이템을 처리하는 함수 (아이템 하나를 받아서 결과 반환)
    
    동작:
    - 각 아이템에 processor 적용
    - 실패한 아이템이 있어도 나머지는 계속 처리
    - 결과를 분류해서 반환
    
    반환:
    {
        "success": [(아이템, 결과), ...],
        "failed": [(아이템, 에러메시지), ...],
        "total": 전체 수,
        "success_rate": 성공률 (0.0~1.0)
    }
    
    예시:
    items = ["010-1234-5678", "잘못된번호", "010-9876-5432", ""]
    result = safe_batch_process(items, validate_phone)
    # result = {
    #     "success": [("010-1234-5678", "01012345678"), ("010-9876-5432", "01098765432")],
    #     "failed": [("잘못된번호", "...에러메시지..."), ("", "...에러메시지...")],
    #     "total": 4,
    #     "success_rate": 0.5
    # }
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 테스트 코드
# ============================================================
if __name__ == "__main__":
    print("=" * 50)
    print("Exercise 04: 예외처리 테스트")
    print("=" * 50)
    
    # 문제 1 테스트
    print("\n📌 문제 1: safe_divide")
    try:
        assert safe_divide(10, 3) == 10 / 3
        assert safe_divide(10, 0) is None
        try:
            safe_divide("a", 3)
            assert False, "ValueError가 나야 함"
        except ValueError as e:
            assert "a" in str(e)
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    # 문제 2 테스트
    print("\n📌 문제 2: validate_phone")
    try:
        assert validate_phone("010-1234-5678") == "01012345678"
        assert validate_phone("01012345678") == "01012345678"
        for bad in ["", "011-1234-5678", "010-abcd-5678", "010-123-456"]:
            try:
                validate_phone(bad)
                assert False, f"'{bad}'에서 InvalidPhoneError가 나야 함"
            except InvalidPhoneError:
                pass
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    # 문제 3 테스트
    print("\n📌 문제 3: process_driver_data")
    try:
        result = process_driver_data({"name": "김철수", "phone": "010-1234-5678", "region": "서울"})
        assert result["phone"] == "01012345678"
        assert result["rating"] is None
        
        result2 = process_driver_data({"name": "김철수", "phone": "010-1234-5678", "region": "서울", "rating": "4.5"})
        assert result2["rating"] == 4.5
        
        try:
            process_driver_data({"name": "김철수", "region": "서울"})
            assert False, "ValueError가 나야 함"
        except ValueError as e:
            assert "phone" in str(e)
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    # 문제 4 테스트
    print("\n📌 문제 4: retry_operation")
    try:
        count = 0
        def flaky():
            nonlocal count
            count += 1
            if count < 3:
                raise ConnectionError("네트워크 오류")
            return "성공!"
        
        result, attempts = retry_operation(flaky, max_retries=5, allowed_exceptions=(ConnectionError,))
        assert result == "성공!"
        assert attempts == 3
        
        def always_fail():
            raise ConnectionError("항상 실패")
        
        try:
            retry_operation(always_fail, max_retries=2, allowed_exceptions=(ConnectionError,))
            assert False, "최대 재시도 초과 시 에러가 나야 함"
        except ConnectionError:
            pass
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    # 문제 5 테스트
    print("\n📌 문제 5: safe_batch_process")
    try:
        items = ["010-1234-5678", "잘못된번호", "010-9876-5432", ""]
        result = safe_batch_process(items, validate_phone)
        assert result["total"] == 4
        assert len(result["success"]) == 2
        assert len(result["failed"]) == 2
        assert result["success_rate"] == 0.5
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    print("\n" + "=" * 50)
