import pytest
from pages.checkout_page import CheckoutPage
@pytest.fixture
def checkout(page):
    return CheckoutPage(page).open()
