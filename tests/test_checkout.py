import pytest
@pytest.mark.parametrize("price,qty,coupon,expected",[(499,2,"","Total: ₹998.00"),(499,2,"SAVE10","Total: ₹898.20"),(100,1,"BAD","Total: ₹100.00")])
def test_cart_totals(checkout,price,qty,coupon,expected):
    checkout.set_cart(price,qty,coupon); assert checkout.total()==expected
def test_invalid_quantity_shows_error(checkout):
    checkout.set_cart(499,0); assert "positive" in checkout.error()
def test_payment_requires_valid_email(checkout):
    assert checkout.pay("not-an-email")=="Enter a valid email"
    assert checkout.pay("qa@example.com")=="Payment successful"
