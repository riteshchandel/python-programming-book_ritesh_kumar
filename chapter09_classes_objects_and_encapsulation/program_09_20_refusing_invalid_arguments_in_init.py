class BankAccount:
    def __init__(self, account_number, opening_balance=0):
        if not account_number.isalnum():
            raise ValueError("Account number must be alphanumeric")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative")
        self.account_number = account_number
        self.balance = opening_balance

good = BankAccount("AC204", 1000)
print(good.account_number, good.balance)

for args in [("AC-205", 500), ("AC206", -50)]:
    try:
        BankAccount(*args)
    except ValueError as e:
        print(f"{args} rejected: {e}")
