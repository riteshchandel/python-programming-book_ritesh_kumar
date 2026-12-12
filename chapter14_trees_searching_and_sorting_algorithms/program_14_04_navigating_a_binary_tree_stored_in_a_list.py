tree = ["A", "B", "C", "D", "E", "F", None]   # level by level

def left(i):   return 2 * i + 1
def right(i):  return 2 * i + 2
def parent(i): return (i - 1) // 2

for i, v in enumerate(tree):
    if v is None:
        continue
    kids = [tree[j] for j in (left(i), right(i))
            if j < len(tree) and tree[j] is not None]
    up = tree[parent(i)] if i else "-"
    print(f"[{i}] {v}: parent {up}, children {kids}")

skewed_height = 4                          # a right-leaning chain of 5
print("slots needed for a skewed tree of 5 nodes:",
      2 ** (skewed_height + 1) - 1)
