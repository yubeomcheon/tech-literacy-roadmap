"""
Phase 3 - Exercise 05: 종합 (async + Pydantic)
================================================
Phase 1~3의 모든 개념을 합쳐서 실전 패턴을 연습
"""
import asyncio
from pydantic import BaseModel, Field, field_validator
from typing import List, Optional
from datetime import datetime

# 문제 1: Pydantic 모델 + async 함수 조합
class APIResponse(BaseModel):
    status: str
    data: Optional[dict] = None
    error: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.now)

async def fetch_and_validate(url: str) -> APIResponse:
    """
    가짜 API를 호출하고 결과를 Pydantic 모델로 검증
    - url에 "error"가 포함되면 에러 응답
    - 아니면 정상 응답
    """
    # TODO
    pass

# 문제 2: 배치고 시나리오 - 대시보드 데이터 수집
class DashboardData(BaseModel):
    total_drivers: int = Field(ge=0)
    active_drivers: int = Field(ge=0)
    total_vacancies: int = Field(ge=0)
    total_partners: int = Field(ge=0)
    fetch_time_ms: float

async def build_dashboard() -> DashboardData:
    """
    3개 API를 동시 호출하여 대시보드 데이터를 구성
    각 API는 asyncio.sleep으로 시뮬레이션
    결과를 DashboardData 모델로 검증하여 반환
    """
    # TODO
    pass

# 문제 3: 배치 검증 + 비동기 처리
class DriverInput(BaseModel):
    name: str = Field(min_length=2)
    phone: str
    region: str
    
    @field_validator("phone")
    @classmethod
    def clean_phone(cls, v):
        v = v.replace("-", "")
        if not v.isdigit() or len(v) != 11:
            raise ValueError("잘못된 전화번호")
        return v

async def process_driver_batch(raw_data: List[dict]) -> dict:
    """
    여러 드라이버 데이터를 검증 + 비동기 저장
    1. Pydantic으로 각 데이터 검증
    2. 검증 통과한 것만 비동기로 "저장" (asyncio.sleep 시뮬레이션)
    3. 결과 분류하여 반환
    
    반환: {"saved": [...], "failed": [...], "total": int}
    """
    # TODO
    pass

if __name__ == "__main__":
    print("=== Exercise 05: 종합 테스트 ===\n")
    try:
        ok = asyncio.run(fetch_and_validate("https://api.test.com/data"))
        assert ok.status == "ok" or ok.status == "success"
        err = asyncio.run(fetch_and_validate("https://api.test.com/error"))
        assert err.error is not None
        print("1. fetch_and_validate ✅")
    except Exception as e: print(f"1. ❌ {e}")
    try:
        dashboard = asyncio.run(build_dashboard())
        assert dashboard.total_drivers >= 0
        print(f"2. build_dashboard ✅ ({dashboard.fetch_time_ms:.0f}ms)")
    except Exception as e: print(f"2. ❌ {e}")
    try:
        data = [
            {"name": "김철수", "phone": "010-1234-5678", "region": "서울"},
            {"name": "", "phone": "010-9999-8888", "region": "경기"},  # name 실패
            {"name": "박민수", "phone": "invalid", "region": "서울"},  # phone 실패
            {"name": "이영희", "phone": "01055556666", "region": "부산"},
        ]
        result = asyncio.run(process_driver_batch(data))
        assert len(result["saved"]) == 2 and len(result["failed"]) == 2
        print("3. process_driver_batch ✅")
    except Exception as e: print(f"3. ❌ {e}")
    
    print("\n🎉 Phase 3 종합 연습 완료! FastAPI 코드의 80%가 읽힐 준비 완료!")
