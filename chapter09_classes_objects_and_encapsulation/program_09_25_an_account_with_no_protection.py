class Account:
    def __init__(self, balance):
        self.balance = balance

acc = Account(1000)
acc.balance = acc.balance - 5000      # nothing stops this
print(acc.balance)                    # an impossible state
acc.balnce = 0                        # a typo creates a new attribute
print(acc.balance, vars(acc))
