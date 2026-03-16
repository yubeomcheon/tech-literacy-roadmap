"""
Phase 1 - Exercise 03: 클래스 & 객체지향
=========================================
클래스의 기본 구조, 상속, 매직 메서드를 연습합니다.

💡 클래스 기본 구조:
   class 이름:
       def __init__(self, 매개변수):
           self.속성 = 값
       
       def 메서드(self):
           return self.속성
"""


# ============================================================
# 문제 1: 기본 클래스 만들기
# ============================================================
class Region:
    """
    지역을 나타내는 클래스
    
    속성:
    - city: str (시/도) — 예: "서울특별시"
    - district: str (구/군) — 예: "강남구"
    
    메서드:
    - full_name() → "서울특별시 강남구" 형태의 문자열 반환
    - short_name() → "서울 강남" 형태의 문자열 반환
      (시/도에서 '특별시', '광역시', '도' 제거, 구/군에서 '구', '군' 제거)
    
    매직 메서드:
    - __str__() → full_name()과 동일
    - __eq__() → city와 district가 모두 같으면 같은 지역
    
    예시:
    r = Region("서울특별시", "강남구")
    r.full_name()  → "서울특별시 강남구"
    r.short_name() → "서울 강남"
    str(r)         → "서울특별시 강남구"
    Region("서울특별시", "강남구") == Region("서울특별시", "강남구")  → True
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 문제 2: 메서드와 상태 관리
# ============================================================
class Shift:
    """
    배차 근무를 나타내는 클래스
    
    속성:
    - driver_name: str
    - date: str (예: "2026-03-16")
    - start_hour: int (0~23)
    - end_hour: int (0~23)
    - status: str (기본값 "scheduled")
    
    메서드:
    - duration() → 근무 시간 반환 (int). end_hour - start_hour
    - start() → status를 "in_progress"로 변경. 이미 시작/완료면 ValueError
    - complete() → status를 "completed"로 변경. 시작 상태가 아니면 ValueError
    - cancel() → status를 "cancelled"로 변경. 이미 완료면 ValueError
    
    매직 메서드:
    - __str__() → "2026-03-16 김철수 09:00-18:00 (scheduled)" 형태
    - __repr__() → "Shift(김철수, 2026-03-16, 9-18, scheduled)" 형태
    
    예시:
    s = Shift("김철수", "2026-03-16", 9, 18)
    s.duration()  → 9
    s.start()     → status가 "in_progress"로
    s.complete()  → status가 "completed"로
    s.start()     → ValueError! (이미 완료된 근무)
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 문제 3: 상속 기초
# ============================================================
class Vehicle:
    """
    기본 차량 클래스 (부모 클래스)
    
    속성:
    - plate_number: str (차량 번호)
    - max_weight: float (최대 적재량, kg)
    - current_weight: float (현재 적재량, 기본값 0)
    
    메서드:
    - load(weight: float) → 적재. 초과하면 ValueError
    - unload(weight: float) → 하역. 현재보다 많으면 ValueError
    - available_capacity() → 남은 적재량 반환
    - __str__() → "차량번호 (현재/최대 kg)"
    """
    # TODO: 여기에 구현하세요
    pass


class DeliveryTruck(Vehicle):
    """
    배송 트럭 클래스 (Vehicle을 상속)
    
    추가 속성:
    - truck_type: str ("1톤", "2.5톤", "5톤" 등)
    - is_refrigerated: bool (냉장 여부, 기본값 False)
    
    메서드 오버라이드:
    - __str__() → "1톤 트럭 12가3456 (500/1000 kg)" 형태
    
    추가 메서드:
    - can_deliver(item_weight: float, needs_cold: bool) → bool
      적재 가능하고, 냉장 필요 시 냉장 트럭이면 True
    
    예시:
    truck = DeliveryTruck("12가3456", 1000, truck_type="1톤", is_refrigerated=True)
    truck.load(500)
    truck.can_deliver(300, needs_cold=True)   → True
    truck.can_deliver(600, needs_cold=False)  → False (용량 초과)
    truck.can_deliver(300, needs_cold=False)  → True
    
    💡 힌트: super().__init__()으로 부모 클래스 초기화
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 문제 4: __len__, __contains__, __getitem__
# ============================================================
class DriverPool:
    """
    드라이버 풀을 관리하는 클래스
    
    속성:
    - name: str (풀 이름)
    - _drivers: list (내부 드라이버 리스트, 외부에서 직접 접근 X)
    
    메서드:
    - add(name: str, region: str) → 드라이버 추가 (딕셔너리로 저장)
    - remove(name: str) → 이름으로 제거. 없으면 ValueError
    - get_by_region(region: str) → 해당 지역 드라이버 리스트
    
    매직 메서드:
    - __len__() → 드라이버 수
    - __contains__(name: str) → "김철수" in pool 형태로 검색 가능
    - __getitem__(index: int) → pool[0] 형태로 접근 가능
    - __iter__() → for driver in pool 형태로 반복 가능
    
    예시:
    pool = DriverPool("서울 1팀")
    pool.add("김철수", "서울")
    pool.add("이영희", "경기")
    len(pool)            → 2
    "김철수" in pool      → True
    pool[0]              → {"name": "김철수", "region": "서울"}
    for d in pool: ...   → 반복 가능
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 문제 5: 종합 — 클래스 간 관계
# ============================================================
class Schedule:
    """
    일일 스케줄을 관리하는 클래스
    
    속성:
    - date: str
    - shifts: List[Shift] (Shift 객체 리스트)
    
    메서드:
    - add_shift(shift: Shift) → Shift 추가. 같은 드라이버가 같은 시간에 겹치면 ValueError
    - get_shifts_by_driver(driver_name: str) → 해당 드라이버의 Shift 리스트
    - total_hours() → 모든 Shift의 총 근무시간 합계
    - summary() → 딕셔너리 반환:
      {"date": str, "total_shifts": int, "total_hours": int, 
       "drivers": [str, ...]}  (중복 없는 드라이버 이름 리스트)
    
    시간 겹침 판단:
    - Shift A(9-14)와 Shift B(13-18)는 겹침 (13시에 겹침)
    - Shift A(9-14)와 Shift B(14-18)는 안 겹침 (14시 정각은 A 종료, B 시작)
    
    💡 힌트: 시간 겹침 조건은 start1 < end2 AND start2 < end1
    """
    # TODO: 여기에 구현하세요
    pass


# ============================================================
# 테스트 코드
# ============================================================
if __name__ == "__main__":
    print("=" * 50)
    print("Exercise 03: 클래스 & 객체지향 테스트")
    print("=" * 50)
    
    # 문제 1 테스트
    print("\n📌 문제 1: Region")
    try:
        r = Region("서울특별시", "강남구")
        assert r.full_name() == "서울특별시 강남구"
        assert r.short_name() == "서울 강남"
        assert str(r) == "서울특별시 강남구"
        assert Region("서울특별시", "강남구") == Region("서울특별시", "강남구")
        assert Region("서울특별시", "강남구") != Region("서울특별시", "서초구")
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    # 문제 2 테스트
    print("\n📌 문제 2: Shift")
    try:
        s = Shift("김철수", "2026-03-16", 9, 18)
        assert s.duration() == 9
        assert s.status == "scheduled"
        s.start()
        assert s.status == "in_progress"
        s.complete()
        assert s.status == "completed"
        try:
            s.start()
            assert False, "완료된 근무에 start() 호출 시 에러가 나야 함"
        except ValueError:
            pass
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    # 문제 3 테스트
    print("\n📌 문제 3: Vehicle & DeliveryTruck")
    try:
        truck = DeliveryTruck("12가3456", 1000, truck_type="1톤", is_refrigerated=True)
        truck.load(500)
        assert truck.available_capacity() == 500
        assert truck.can_deliver(300, needs_cold=True) == True
        assert truck.can_deliver(600, needs_cold=False) == False
        
        normal_truck = DeliveryTruck("34나5678", 2000, truck_type="2.5톤")
        assert normal_truck.can_deliver(100, needs_cold=True) == False  # 냉장 아님
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    # 문제 4 테스트
    print("\n📌 문제 4: DriverPool")
    try:
        pool = DriverPool("서울 1팀")
        pool.add("김철수", "서울")
        pool.add("이영희", "경기")
        assert len(pool) == 2
        assert "김철수" in pool
        assert "박민수" not in pool
        assert pool[0]["name"] == "김철수"
        names = [d["name"] for d in pool]
        assert names == ["김철수", "이영희"]
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    # 문제 5 테스트
    print("\n📌 문제 5: Schedule")
    try:
        sched = Schedule("2026-03-16")
        sched.add_shift(Shift("김철수", "2026-03-16", 9, 14))
        sched.add_shift(Shift("김철수", "2026-03-16", 14, 18))  # 안 겹침 (14시 정각)
        sched.add_shift(Shift("이영희", "2026-03-16", 9, 18))
        
        try:
            sched.add_shift(Shift("김철수", "2026-03-16", 13, 17))  # 겹침!
            assert False, "시간 겹침인데 에러가 안 남"
        except ValueError:
            pass
        
        assert sched.total_hours() == 14  # 5 + 4 + 9 = 18... wait
        summary = sched.summary()
        assert summary["total_shifts"] == 3
        assert set(summary["drivers"]) == {"김철수", "이영희"}
        print("   ✅ 통과!")
    except Exception as e:
        print(f"   ❌ {type(e).__name__}: {e}")
    
    print("\n" + "=" * 50)
