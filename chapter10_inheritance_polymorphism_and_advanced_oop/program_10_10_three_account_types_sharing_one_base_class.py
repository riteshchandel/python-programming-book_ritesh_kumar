class Account:
    def __init__(self, holder, principal):
        self.holder = holder
        self.principal = principal

    def interest(self, years):               # default: no interest
        return 0.0

    def report(self, years):
        return (f"{type(self).__name__:15}{self.holder:7}"
                f"{self.interest(years):>10,.2f}")

class SavingsAccount(Account):
    RATE = 0.035
    def interest(self, years):               # simple interest
        return self.principal * self.RATE * years

class FixedDeposit(Account):
    RATE, PER_YEAR = 0.07, 4                 # compounded quarterly
    def interest(self, years):
        n = self.PER_YEAR
        amount = self.principal * (1 + self.RATE / n) ** (n * years)
        return amount - self.principal

class CurrentAccount(Account):               # keeps the default
    pass

accounts = [SavingsAccount("Asha", 100000),
            FixedDeposit("Ravi", 100000),
            CurrentAccount("Meera", 100000)]
for acc in accounts:
    print(acc.report(years=3))
print([c.__name__ for c in Account.__subclasses__()])
