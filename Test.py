def greet(name: str) -> str:
    """이름을 받아 인사말을 돌려줍니다."""
    return f"안녕하세요, {name}님!"


def add(a: int, b: int) -> int:
    """두 수를 더한 값을 돌려줍니다."""
    return a + b


if __name__ == "__main__":
    print(greet("Test-2"))
    print(f"1 + 2 = {add(1, 2)}")
