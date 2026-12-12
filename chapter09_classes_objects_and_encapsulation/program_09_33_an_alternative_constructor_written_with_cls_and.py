class Account:
    def __init__(self, number, balance):
        self.number = number
        self.balance = balance

    @classmethod
    def from_csv(cls, line):                 # uses cls: correct
        number, balance = line.split(",")
        return cls(number, float(balance))

    @classmethod
    def from_csv_fixed(cls, line):           # hard-codes Account
        number, balance = line.split(",")
        return Account(number, float(balance))

class SavingsAccount(Account):
    RATE = 0.035
    def interest(self):
        return round(self.balance * SavingsAccount.RATE, 2)

s = SavingsAccount.from_csv("SB-11,20000")
print(type(s).__name__, s.interest())
t = SavingsAccount.from_csv_fixed("SB-12,20000")
print(type(t).__name__, hasattr(t, "interest"))
