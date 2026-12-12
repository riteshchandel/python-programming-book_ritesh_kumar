class Calculator:
    def add(self, a, b):
        return a + b

    def add(self, a, b, c):             # replaces the first add()
        return a + b + c

calc = Calculator()
print(calc.add(1, 2, 3))
try:
    print(calc.add(1, 2))
except TypeError as e:
    print("TypeError:", e)
print([n for n in vars(Calculator) if not n.startswith("__")])
