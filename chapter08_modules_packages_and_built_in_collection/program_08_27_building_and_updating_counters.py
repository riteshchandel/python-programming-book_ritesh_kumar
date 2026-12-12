from collections import Counter

print(Counter("banana"))
print(Counter([80, 90, 80, 75, 90, 80]))

visits = Counter()
visits["home"] += 1                   # no KeyError for a new key
visits["courses"] += 3
visits["home"] += 2
print(visits["home"], visits["contact"], "contact" in visits)

stock = Counter({"notebook": 10, "pen": 20})
stock.update(["pen", "pencil", "pen"])          # adds, never replaces
stock.update({"notebook": 5, "eraser": 4})
print(stock)
print(stock.total(), sorted(stock.elements())[:4])
