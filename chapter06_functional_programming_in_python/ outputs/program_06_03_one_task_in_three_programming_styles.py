# Procedural: change the existing list step by step
prices = [100, 200, 300]
for i in range(len(prices)):
    prices[i] = round(prices[i] * 1.05, 2)
print("procedural   :", prices)

# Functional: build a new list from the old one
original = [100, 200, 300]
revised = [round(p * 1.05, 2) for p in original]
print("functional   :", original, "->", revised)

# Object-oriented: the rule lives inside a pricing policy object
class PricingPolicy:
    def __init__(self, increase):
        self.increase = increase
    def apply(self, price):
        return round(price * (1 + self.increase), 2)

policy = PricingPolicy(0.05)
print("object-based :", [policy.apply(p) for p in original])
