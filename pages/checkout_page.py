from pathlib import Path
class CheckoutPage:
    def __init__(self, page): self.page = page
    def open(self):
        self.page.goto((Path(__file__).parents[1]/"demo/index.html").as_uri()); return self
    def set_cart(self, price, qty, coupon=""):
        self.page.fill("#price", str(price)); self.page.fill("#qty", str(qty)); self.page.fill("#coupon", coupon); self.page.click("#apply")
    def total(self): return self.page.inner_text("#total")
    def error(self): return self.page.inner_text("#error")
    def pay(self, email):
        self.page.fill("#email", email); self.page.click("#pay"); return self.page.inner_text("#paystatus")
