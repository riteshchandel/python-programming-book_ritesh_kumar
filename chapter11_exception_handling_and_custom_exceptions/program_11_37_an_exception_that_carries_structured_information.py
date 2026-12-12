class InsufficientFundsError(Exception):
    def __init__(self, account, balance, requested):
        self.account = account
        self.balance = balance
        self.requested = requested
        super().__init__(account, balance, requested)

    @property
    def shortfall(self):
        return self.requested - self.balance

    def __str__(self):
        return (f"account {self.account}: "
                f"balance Rs. {self.balance:,}, "
                f"requested Rs. {self.requested:,}")

class Account:
    def __init__(self, number, balance):
        self.number, self.balance = number, balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(self.number, self.balance,
                                         amount)
        self.balance -= amount

acc = Account("SB-1021", 12500)
try:
    acc.withdraw(20000)
except InsufficientFundsError as e:
    print(e)
    print(f"Add Rs. {e.shortfall:,} or withdraw less.")
    print("balance unchanged:", acc.balance)
