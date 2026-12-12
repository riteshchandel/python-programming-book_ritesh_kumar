class Calculator:
    def add(self, a, b, c=0):                    # default argument
        return a + b + c

    def total(self, *values):                    # any number
        return sum(values)

    def bill(self, amount, *, discount=0, gst=0.18):   # keywords
        return round(amount * (1 - discount) * (1 + gst), 2)

calc = Calculator()
print(calc.add(2, 3), calc.add(2, 3, 4))
print(calc.total(), calc.total(5), calc.total(1, 2, 3, 4, 5))
print(calc.bill(1000), calc.bill(1000, discount=0.1),
      calc.bill(1000, gst=0.05))
