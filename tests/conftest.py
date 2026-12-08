import pytest

from src.shop.cart import Cart


@pytest.fixture
def empty_cart():
    return Cart()


@pytest.fixture
def filled_cart():
    cart = Cart()
    cart.add_item("яблуко", 10.0, 3)
    cart.add_item("хліб", 25.5, 1)
    return cart
