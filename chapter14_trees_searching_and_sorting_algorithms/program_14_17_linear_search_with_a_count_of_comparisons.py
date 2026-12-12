def linear_search(items, target):
    """Return (index of first match or -1, comparisons made)."""
    comparisons = 0
    for i, x in enumerate(items):
        comparisons += 1
        if x == target:
            return i, comparisons
    return -1, comparisons

pnr_list = ["4521873390", "6650021984", "2210985543", "7789012345",
            "2210985543"]
for pnr in ["4521873390", "2210985543", "1111111111"]:
    print(pnr, linear_search(pnr_list, pnr))
