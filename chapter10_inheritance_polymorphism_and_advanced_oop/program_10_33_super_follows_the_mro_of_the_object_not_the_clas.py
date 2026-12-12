class Root:
    def who(self):
        return ["Root"]

class Left(Root):
    def who(self):
        return ["Left"] + super().who()

class Right(Root):
    def who(self):
        return ["Right"] + super().who()

class Final(Left, Right):
    def who(self):
        return ["Final"] + super().who()

print(Left().who())                 # in a Left object: Left -> Root
print(Final().who())                # in a Final object: Left -> Right!
obj = Final()
print(super(Left, obj).who())       # "next after Left in obj's MRO"
