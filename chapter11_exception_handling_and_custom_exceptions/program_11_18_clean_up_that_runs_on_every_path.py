def withdraw(balance, amount):
    print(f"  lock account (amount {amount})")
    try:
        if amount > balance:
            raise ValueError("insufficient balance")
        return balance - amount
    finally:
        print("  unlock account")        # runs on every path

print(withdraw(5000, 1200))
try:
    withdraw(5000, 9000)
except ValueError as e:
    print("  caller sees:", e)
