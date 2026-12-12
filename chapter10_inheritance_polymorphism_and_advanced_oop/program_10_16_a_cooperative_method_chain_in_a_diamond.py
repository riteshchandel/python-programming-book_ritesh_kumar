class Root:
    def setup(self):
        print("Root.setup")

class Left(Root):
    def setup(self):
        print("Left.setup")
        super().setup()

class Right(Root):
    def setup(self):
        print("Right.setup")
        super().setup()

class Final(Left, Right):
    def setup(self):
        print("Final.setup")
        super().setup()

Final().setup()
print([c.__name__ for c in Final.__mro__])
