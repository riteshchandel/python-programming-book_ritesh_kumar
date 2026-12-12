class Account:
    def __init__(self, balance):
        self.__balance = balance      # name will be mangled

account = Account(500)
print(account._Account__balance)      # the mangled name
print(hasattr(account, "__balance"))  # the written name is hidden
