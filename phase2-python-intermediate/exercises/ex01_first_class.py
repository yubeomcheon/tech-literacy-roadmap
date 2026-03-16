"""
Phase 2 - Exercise 01: 일급 객체 (First-class Functions)
========================================================
함수를 변수에 담고, 인자로 전달하고, 반환하는 연습
"""

def shout(text: str) -> str:
    return text.upper() + "!"

def whisper(text: str) -> str:
    return text.lower() + "..."

# 문제 1: is_loud가 True면 shout 함수, False면 whisper 함수를 반환
def pick_style(is_loud: bool):
    # TODO
    pass

# 문제 2: 리스트의 모든 항목에 func를 적용하여 새 리스트 반환
def apply_to_all(items: list, func) -> list:
    # TODO
    pass

# 문제 3: 주어진 factor로 곱하는 함수를 반환
def make_multiplier(factor: int):
    # TODO (힌트: 내부 함수를 만들어서 반환)
    pass

# 문제 4: 포맷터 레지스트리 - register(name, func), format_text(name, text) 반환
def create_formatter_registry():
    # TODO (힌트: 딕셔너리를 클로저로 공유)
    pass

# 문제 5: 여러 함수를 순서대로 적용하는 새 함수 반환
# chain(str.strip, str.lower)("  HELLO  ") -> "hello"
def chain(*funcs):
    # TODO
    pass

if __name__ == "__main__":
    print("=== Exercise 01: 일급 객체 테스트 ===")
    try:
        assert pick_style(True)("hello") == "HELLO!"
        assert pick_style(False)("hello") == "hello..."
        print("1. pick_style ✅")
    except: print("1. pick_style ❌")
    try:
        assert apply_to_all([1,2,3], lambda x: x*2) == [2,4,6]
        print("2. apply_to_all ✅")
    except: print("2. apply_to_all ❌")
    try:
        assert make_multiplier(2)(5) == 10
        assert make_multiplier(3)(5) == 15
        print("3. make_multiplier ✅")
    except: print("3. make_multiplier ❌")
    try:
        reg, fmt = create_formatter_registry()
        reg("upper", str.upper)
        assert fmt("upper", "hello") == "HELLO"
        print("4. formatter_registry ✅")
    except: print("4. formatter_registry ❌")
    try:
        process = chain(str.strip, str.lower, lambda s: s.replace(" ", "_"))
        assert process("  Hello World  ") == "hello_world"
        print("5. chain ✅")
    except: print("5. chain ❌")
