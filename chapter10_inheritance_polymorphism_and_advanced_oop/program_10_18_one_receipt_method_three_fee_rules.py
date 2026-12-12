class Payment:
    def __init__(self, amount):
        self.amount = amount

    def fee(self):
        return 0.0

    def receipt(self):
        total = self.amount + self.fee()
        return (f"{type(self).__name__:11} amount {self.amount:>7.2f}"
                f"  fee {self.fee():>6.2f}  total {total:>8.2f}")

class UPIPayment(Payment):
    pass                                    # no fee for UPI

class CardPayment(Payment):
    def fee(self):
        return round(self.amount * 0.018, 2)   # 1.8% card charge

class NetBanking(Payment):
    def fee(self):
        return 10.0                         # flat charge

cart_total = 2499.0
for p in (UPIPayment(cart_total), CardPayment(cart_total),
          NetBanking(cart_total)):
    print(p.receipt())                  # one call, three behaviours
