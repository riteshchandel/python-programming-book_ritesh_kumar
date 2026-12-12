class Wallet:
    DAILY_LIMIT = 10000

    def __init__(self, owner):
        self.owner = owner
        self._balance = 0
        self._spent_today = 0
        self._log = []

    def add_money(self, amount):
        if amount <= 0:
            return "rejected: amount must be positive"
        self._balance += amount
        self._log.append(("added", amount))
        return "ok"

    def pay(self, payee, amount):
        if amount <= 0:
            return "rejected: amount must be positive"
        if amount > self._balance:
            return "rejected: insufficient balance"
        if self._spent_today + amount > Wallet.DAILY_LIMIT:
            return "rejected: daily limit exceeded"
        self._balance -= amount
        self._spent_today += amount
        self._log.append((f"paid {payee}", amount))
        return "ok"

    def balance(self):
        return self._balance

w = Wallet("Asha")
print(w.add_money(15000))
for payee, amt in [("Grocer", 2400), ("Metro", -40),
                   ("Landlord", 8000), ("Cab", 300)]:
    print(f"{payee:9}{amt:>6}  {w.pay(payee, amt)}")
print("Balance:", w.balance())
