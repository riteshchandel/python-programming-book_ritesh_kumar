stock = {"notebook": 120, "pen": 300, "stapler": 35}
items = stock.keys()                     # a live view, not a copy
print(items, len(items))
stock["highlighter"] = 60                # the view sees the change
print(items)

low = {k: v for k, v in stock.items() if v < 100}
print("low stock:", low)
print("total units:", sum(stock.values()))
print(stock.keys() & {"pen", "eraser"})  # keys views support set ops
try:
    for k in stock:
        if stock[k] < 50:
            del stock[k]                 # size changes mid-loop
except RuntimeError as e:
    print("RuntimeError:", e)
for k in list(stock):                    # iterate over a copy instead
    if stock[k] < 50:
        del stock[k]
print(stock)
