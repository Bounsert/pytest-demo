def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Ділення на нуль")
    return a / b


def is_even(n: int) -> bool:
    return n % 2 == 0
