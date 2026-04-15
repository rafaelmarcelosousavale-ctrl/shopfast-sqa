import pytest
from src.payment_service import PaymentService

class DummyUser:
    def __init__(self, balance):
        self.balance = balance

class DummyCart:
    def __init__(self, total):
        self.total = total

class DummyCoupon:
    def __init__(self, percentage, valid=True):
        self.percentage = percentage
        self._valid = valid

    def is_valid(self):
        return self._valid


def test_apply_coupon_success():
    service = PaymentService()
    user = DummyUser(balance=200)
    cart = DummyCart(total=100)
    coupon = DummyCoupon(percentage=10)

    final = service.apply_coupon(user, cart, coupon)

    assert final == 90


def test_invalid_coupon():
    service = PaymentService()
    user = DummyUser(balance=200)
    cart = DummyCart(total=100)
    coupon = DummyCoupon(percentage=10, valid=False)

    with pytest.raises(ValueError):
        service.apply_coupon(user, cart, coupon)


def test_insufficient_balance():
    service = PaymentService()
    user = DummyUser(balance=50)
    cart = DummyCart(total=100)
    coupon = DummyCoupon(percentage=10)

    with pytest.raises(ValueError):
        service.apply_coupon(user, cart, coupon)