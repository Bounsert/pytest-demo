import pytest


def test_new_cart_is_empty(empty_cart):
    assert empty_cart.total() == 0
    assert empty_cart.count() == 0


def test_total(filled_cart):
    assert filled_cart.total() == 55.5


def test_count(filled_cart):
    assert filled_cart.count() == 4


def test_add_same_item_increases_quantity(filled_cart):
    filled_cart.add_item("яблуко", 10.0, 2)
    assert filled_cart.items["яблуко"] == (10.0, 5)


def test_remove_item(filled_cart):
    filled_cart.remove_item("хліб")
    assert "хліб" not in filled_cart.items
    assert filled_cart.total() == 30.0


def test_remove_missing_item(empty_cart):
    with pytest.raises(KeyError):
        empty_cart.remove_item("молоко")


@pytest.mark.parametrize("percent, expected", [(0, 55.5), (10, 49.95), (100, 0.0)])
def test_discount(filled_cart, percent, expected):
    assert filled_cart.apply_discount(percent) == expected


@pytest.mark.parametrize("percent", [-1, 101])
def test_invalid_discount(filled_cart, percent):
    with pytest.raises(ValueError):
        filled_cart.apply_discount(percent)


@pytest.mark.parametrize(
    "price, quantity",
    [(-5, 1), (10, 0), (10, -2)],
)
def test_add_invalid_item(empty_cart, price, quantity):
    with pytest.raises(ValueError):
        empty_cart.add_item("тест", price, quantity)


@pytest.mark.slow
def test_large_cart_performance(empty_cart):
    for i in range(10_000):
        empty_cart.add_item(f"item{i}", 1.0)
    assert empty_cart.count() == 10_000
