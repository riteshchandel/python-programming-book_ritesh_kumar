def add_item(item, items=[]):         # the trap
    items.append(item)
    return items

print(add_item("Pen"))
print(add_item("Notebook"))           # same list as before!
print("Stored default:", add_item.__defaults__)

def add_item_safe(item, items=None):  # the safe pattern
    if items is None:
        items = []                    # a new list on every call
    items.append(item)
    return items

print(add_item_safe("Pen"))
print(add_item_safe("Notebook"))
cart = ["Bag"]
print(add_item_safe("Pen", cart))
