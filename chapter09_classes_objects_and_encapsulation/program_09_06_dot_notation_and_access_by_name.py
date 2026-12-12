class Product:
    category = "Stationery"

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display(self):
        return f"{self.name}: Rs. {self.price:.2f}"

item = Product("Notebook", 85)
print(item.name, "|", item.category)
print(item.display())

field = "price"                       # name known only at run time
print(hasattr(item, field), getattr(item, field))
setattr(item, field, 90)
print(item.price)
print(getattr(item, "discount", 0))   # default if missing
delattr(item, field)
print(hasattr(item, field))
