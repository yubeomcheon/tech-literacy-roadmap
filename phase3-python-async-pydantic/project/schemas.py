"""
Phase 3 실습 프로젝트 Part B: 배치고용 Pydantic 모델 5개
==========================================================
README.md 요구사항을 참고하여 직접 구현하세요.

구현할 모델:
1. DriverCreate — 드라이버 생성 요청
2. DriverResponse — 드라이버 응답 (민감 정보 제외)
3. VacancyCreate — 공석 생성 (날짜 범위 검증)
4. AttendanceRecord — 출석 기록
5. DashboardStats — 대시보드 통계 응답
"""
from pydantic import BaseModel, Field, field_validator, model_validator
from typing import Optional, List
from datetime import datetime, date

# TODO: 여기에 5개 모델을 구현하세요
