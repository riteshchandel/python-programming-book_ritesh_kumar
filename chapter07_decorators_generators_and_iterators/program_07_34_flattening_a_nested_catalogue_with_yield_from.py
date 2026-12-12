catalogue = {
    "Electronics": {"Mobiles": ["Phone A", "Phone B"],
                    "Audio": ["Earbuds", "Speaker"]},
    "Books": ["Python", "DSA"],
    "Stationery": [],
}

def items(node):
    """Yield every leaf item of a nested catalogue."""
    if isinstance(node, dict):
        for child in node.values():
            yield from items(child)       # delegate to a subgenerator
    else:
        yield from node

print(list(items(catalogue)))

def count_lines(lines):
    n = 0
    for line in lines:
        yield line.upper()
        n += 1
    return n                              # value of 'yield from'

def report(lines):
    total = yield from count_lines(lines)
    yield f"({total} lines)"

print(list(report(["alpha", "beta", "gamma"])))
