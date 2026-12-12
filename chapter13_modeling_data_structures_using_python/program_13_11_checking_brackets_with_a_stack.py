PAIRS = {")": "(", "]": "[", "}": "{"}

def check(text):
    stack = []                                  # (bracket, position)
    for pos, ch in enumerate(text):
        if ch in "([{":
            stack.append((ch, pos))
        elif ch in PAIRS:
            if not stack:
                return f"unexpected {ch!r} at {pos}"
            opener, where = stack.pop()
            if opener != PAIRS[ch]:
                return f"{ch!r} at {pos} does not match {opener!r}"
    if stack:
        opener, where = stack[-1]
        return f"{opener!r} at {where} never closed"
    return "balanced"

for t in ["marks[i] = (a + b) * {'x': [1, 2]}['x'][0]",
          "print((total / count)",
          "items = [1, 2, 3)]",
          "x = (a + b))"]:
    print(f"{t:42} {check(t)}")
