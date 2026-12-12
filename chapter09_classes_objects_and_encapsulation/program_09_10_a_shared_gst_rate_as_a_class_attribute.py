class Invoice:
    GST_RATE = 0.18              # class attribute: one value

    def __init__(self, number, amount):
        self.number = number         # instance attributes
        self.amount = amount

    def total(self):
        return round(self.amount * (1 + Invoice.GST_RATE), 2)

a = Invoice("INV-101", 1000)
b = Invoice("INV-102", 2500)
print(a.total(), b.total())
print(a.GST_RATE, b.GST_RATE, Invoice.GST_RATE)

Invoice.GST_RATE = 0.12              # change once, seen by all
print(a.total(), b.total())
