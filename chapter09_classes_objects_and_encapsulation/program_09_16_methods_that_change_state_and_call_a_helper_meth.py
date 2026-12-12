class BankAccount:
    def __init__(self, holder, balance=0):
        self.holder = holder
        self.balance = balance
        self.history = []

    def _record(self, kind, amount):          # helper method
        self.history.append((kind, amount, self.balance))

    def deposit(self, amount):
        if amount <= 0:
            return False
        self.balance += amount
        self._record("credit", amount)
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        self._record("debit", amount)
        return True

    def statement(self):
        for kind, amount, after in self.history:
            print(f"{kind:7}{amount:>8}{after:>10}")

acc = BankAccount("Kabir", 5000)
print(acc.deposit(1500), acc.withdraw(9000), acc.withdraw(2000))
acc.statement()
print("Balance:", acc.balance)
