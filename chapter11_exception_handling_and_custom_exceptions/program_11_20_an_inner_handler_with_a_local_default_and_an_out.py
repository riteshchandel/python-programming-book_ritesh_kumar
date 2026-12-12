prices = {"pen": 10, "notebook": 45}

def line_total(line):
    try:
        item, qty_text = line.split(":")
        try:
            qty = int(qty_text)
        except ValueError:
            qty = 1                         # inner: a local default
            print(f"  {line!r}: bad quantity, using 1")
        return prices[item] * qty
    except KeyError as e:                   # outer: unknown item
        print(f"  {line!r}: unknown item {e}")
        return 0

order = ["pen:3", "notebook:two", "stapler:1"]
print("Total:", sum(line_total(l) for l in order))
