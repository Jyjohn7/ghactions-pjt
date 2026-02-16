def add(a: int, b: int) -> int:
    return a + b


def subtract(a: int, b: int) -> int:
    return a - b


def multiply(a: int, b: int) -> int:
    return a * b


def divide(a: int, b: int) --> float:
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다")
    return a / b
