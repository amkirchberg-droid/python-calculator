def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


if __name__ == "__main__":
    print("Simple Calculator")
    print("-----------------")
    print(f"3 + 4 = {add(3, 4)}")
    print(f"10 - 3 = {subtract(10, 3)}")
    print(f"6 * 7 = {multiply(6, 7)}")
    print(f"15 / 4 = {divide(15, 4)}")
