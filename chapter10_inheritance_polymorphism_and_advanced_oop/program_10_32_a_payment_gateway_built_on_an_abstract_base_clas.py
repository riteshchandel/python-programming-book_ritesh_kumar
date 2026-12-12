from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    def __init__(self, payer):
        self.payer = payer

    @abstractmethod
    def authorise(self, amount): ...       # each method checks its way

    @abstractmethod
    def fee(self, amount): ...

    def pay(self, amount):                  # common, concrete workflow
        if amount <= 0:
            return "rejected: invalid amount"
        if not self.authorise(amount):
            return "rejected: not authorised"
        total = amount + self.fee(amount)
        return f"paid Rs. {total:,.2f} by {type(self).__name__}"

class UPI(PaymentMethod):
    LIMIT = 100000                          # per-transaction limit
    def authorise(self, amount):
        return amount <= UPI.LIMIT
    def fee(self, amount):
        return 0.0

class Card(PaymentMethod):
    def authorise(self, amount):
        return amount <= 50000              # card's available credit
    def fee(self, amount):
        return round(amount * 0.018, 2)

class NetBanking(PaymentMethod):
    def authorise(self, amount):
        return True
    def fee(self, amount):
        return 10.0

def checkout(method: PaymentMethod, amount):
    return method.pay(amount)               # knows only the interface

for m in (UPI("asha@upi"), Card("4xxx-1234"), NetBanking("SBI-77")):
    print(f"{type(m).__name__:11}", checkout(m, 75000))
