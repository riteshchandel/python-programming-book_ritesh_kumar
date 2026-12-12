class Account:
    def __init__(self, number, balance=0):
        self.number = number
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount

    def __str__(self):
        kind = type(self).__name__
        return f"{kind} {self.number}: Rs. {self.balance}"

class SavingsAccount(Account):
    RATE = 0.035                          # 3.5 per cent a year

    def add_interest(self):
        self.balance += round(self.balance * self.RATE, 2)

sb = SavingsAccount("SB-1021", 20000)
sb.deposit(5000)                          # inherited
sb.add_interest()                         # its own
print(sb)                                 # inherited __str__ uses
print(Account("AC-7", 100))               # the real class name
