def greet(name: str) -> str:
    """이름을 받아 인사말을 돌려줍니다."""
    return f"안녕하세요, {name}님!"


def add(a: int, b: int) -> int:
    """두 수를 더한 값을 돌려줍니다."""
    return a + b


def read_int(prompt: str) -> int:
    """정수가 입력될 때까지 다시 물어봅니다."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("정수를 입력해 주세요.")


if __name__ == "__main__":
    name = input("이름을 입력하세요: ")
    print(greet(name))

    a = read_int("첫 번째 수: ")
    b = read_int("두 번째 수: ")
    print(f"{a} + {b} = {add(a, b)}")
