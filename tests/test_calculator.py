import pytest

from src.calculator import add, subtract, multiply, divide, is_even


@pytest.mark.parametrize(
    "a, b, expected",
    [(1, 2, 3), (-1, 1, 0), (0, 0, 0), (2.5, 2.5, 5.0)],
)
def test_add(a, b, expected):
    assert add(a, b) == expected


def test_subtract():
    assert subtract(10, 4) == 6


def test_multiply():
    assert multiply(3, 4) == 12


def test_divide():
    assert divide(10, 4) == 2.5


def test_divide_by_zero():
    with pytest.raises(ValueError, match="Ділення на нуль"):
        divide(1, 0)


@pytest.mark.parametrize("n, expected", [(2, True), (3, False), (0, True), (-4, True)])
def test_is_even(n, expected):
    assert is_even(n) is expected
