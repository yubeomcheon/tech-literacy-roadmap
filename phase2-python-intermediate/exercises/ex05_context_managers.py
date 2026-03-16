"""
Phase 2 - Exercise 05: 컨텍스트 매니저
========================================
with문과 리소스 관리를 연습
"""

# 문제 1: 클래스 기반 컨텍스트 매니저
class Timer:
    """
    with Timer("작업명") as t:
        time.sleep(0.1)
    # 자동으로 "[작업명] 0.10초 소요" 출력
    # t.elapsed로 경과시간 접근 가능
    """
    # TODO: __init__, __enter__, __exit__ 구현
    pass

# 문제 2: 클래스 기반 - DB 연결 시뮬레이션
class DatabaseConnection:
    """
    with DatabaseConnection("test_db") as db:
        db.execute("SELECT 1")
    # 자동으로 연결 해제. 에러 나도 연결 해제 보장.
    메서드: connect(), execute(query), close()
    execute()는 연결 안 됐으면 RuntimeError
    """
    # TODO
    pass

# 문제 3: contextlib 활용
from contextlib import contextmanager

@contextmanager
def log_block(block_name: str):
    """
    with log_block("데이터 처리"):
        do_something()
    # 시작: ">>> [데이터 처리] 시작" 출력
    # 정상 종료: "<<< [데이터 처리] 완료" 출력
    # 에러 시: "!!! [데이터 처리] 실패: {에러}" 출력 (에러는 다시 raise)
    """
    # TODO
    pass

# 문제 4: FastAPI get_db 패턴 시뮬레이션
class FakeDB:
    """테스트용 가짜 DB"""
    def __init__(self):
        self.connected = True
        self.queries = []
    def query(self, sql): self.queries.append(sql); return f"결과: {sql}"
    def close(self): self.connected = False

def get_db():
    """
    FastAPI에서 흔히 보는 패턴을 직접 구현!
    yield로 DB를 제공하고, 끝나면 자동으로 close()
    
    사용:
    db_gen = get_db()
    db = next(db_gen)      # DB 연결 얻기
    db.query("SELECT 1")   # 사용
    # 끝나면 db.close() 자동 호출
    """
    # TODO
    pass

# 문제 5: 중첩 컨텍스트 매니저
class TransactionManager:
    """
    트랜잭션 관리자. begin-commit 또는 begin-rollback
    
    with TransactionManager() as tx:
        tx.add_operation("INSERT ...")
        tx.add_operation("UPDATE ...")
    # 정상: 자동 commit
    # 에러: 자동 rollback
    
    속성: operations(list), committed(bool), rolled_back(bool)
    """
    # TODO
    pass

if __name__ == "__main__":
    import time
    print("=== Exercise 05: 컨텍스트 매니저 테스트 ===")
    try:
        with Timer("테스트") as t:
            time.sleep(0.05)
        assert t.elapsed >= 0.04
        print("1. Timer ✅")
    except: print("1. Timer ❌")
    try:
        with DatabaseConnection("test") as db:
            result = db.execute("SELECT 1")
        assert not db.connected  # 자동 close 확인
        print("2. DatabaseConnection ✅")
    except: print("2. DatabaseConnection ❌")
    try:
        with log_block("테스트"):
            pass
        print("3. log_block ✅")
    except: print("3. log_block ❌")
    try:
        gen = get_db()
        db = next(gen)
        db.query("SELECT 1")
        try: next(gen)
        except StopIteration: pass
        assert not db.connected
        print("4. get_db ✅")
    except: print("4. get_db ❌")
    try:
        with TransactionManager() as tx:
            tx.add_operation("INSERT")
            tx.add_operation("UPDATE")
        assert tx.committed and not tx.rolled_back
        try:
            with TransactionManager() as tx2:
                tx2.add_operation("DELETE")
                raise ValueError("실패!")
        except ValueError: pass
        assert tx2.rolled_back and not tx2.committed
        print("5. TransactionManager ✅")
    except: print("5. TransactionManager ❌")
