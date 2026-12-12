class Cart:
    def __init__(self):
        self.lines = []
        self.discount = 0

    def add(self, item, price, qty=1):
        self.lines.append((item, price, qty))
        return self                     # allows chaining

    def apply_coupon(self, percent):
        self.discount = percent
        return self

    def total(self):
        gross = sum(price * qty for _, price, qty in self.lines)
        return gross * (100 - self.discount) / 100

cart = (Cart()
        .add("USB cable", 299)
        .add("Notebook", 85, qty=4)
        .apply_coupon(10))
print(len(cart.lines), "lines, payable Rs.", cart.total())
