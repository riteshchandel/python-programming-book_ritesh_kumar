# Procedural style: the balance travels between function calls
def deposit(balance, amount):
    if amount > 0:
        return balance + amount
    return balance

balance = deposit(1500, 500)
print("Procedural:", balance)

# Object-oriented style: the account keeps its own balance
class Account:
    def __init__(self, opening_balance=0):
        self.balance = opening_balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

account = Account(1500)
account.deposit(500)
print("Object-oriented:", account.balance)
