from dataclasses import dataclass, field

@dataclass
class Order:
    order_id: str
    customer: str
    items: list = field(default_factory=list)   # fresh list each time
    express: bool = False

    def __post_init__(self):                     # runs after __init__
        if not self.order_id.startswith("OD"):
            raise ValueError("order id must start with OD")

a = Order("OD101", "Asha")
b = Order("OD102", "Ravi", express=True)
a.items.append("earphones")
print(a)
print(b)
print(a == Order("OD101", "Asha", ["earphones"]))
try:
    Order("X1", "Meera")
except ValueError as e:
    print("ValueError:", e)
