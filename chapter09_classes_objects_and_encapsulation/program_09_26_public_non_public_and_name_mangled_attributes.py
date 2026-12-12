class Account:
    def __init__(self, holder, pin):
        self.holder = holder            # public
        self._attempts = 0              # internal, by convention
        self.__pin = pin                # name-mangled

    def verify(self, pin):
        self._attempts += 1
        return pin == self.__pin        # works inside the class

acc = Account("Riya", "4321")
print(acc.holder, acc._attempts)
print(acc.verify("1111"), acc.verify("4321"))
try:
    print(acc.__pin)
except AttributeError as e:
    print("AttributeError:", e)
print(list(vars(acc)))
print(acc._Account__pin)                # mangled name: not secret
