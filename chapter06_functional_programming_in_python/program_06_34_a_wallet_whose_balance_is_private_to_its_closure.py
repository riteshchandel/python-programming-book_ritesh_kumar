def make_wallet(owner, balance=0):
    history = []

    def deposit(amount):
        nonlocal balance
        balance += amount
        history.append(f"+{amount}")
        return balance

    def pay(amount):
        nonlocal balance
        if amount > balance:
            history.append(f"declined {amount}")
            return False
        balance -= amount
        history.append(f"-{amount}")
        return True

    def statement():
        return owner, balance, list(history)    # a copy of history

    return deposit, pay, statement

deposit, pay, statement = make_wallet("Asha", 500)
deposit(1000)
print(pay(1200), pay(800))
print(statement())
try:
    print(balance)
except NameError as e:
    print("NameError:", e)                   # state is private
