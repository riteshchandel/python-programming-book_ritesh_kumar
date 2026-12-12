def linear_search(values, target):
    comparisons = 0
    for index, value in enumerate(values):
        comparisons += 1                  # the basic operation
        if value == target:
            return index, comparisons
    return -1, comparisons

for n in (10, 1000):
    register = list(range(1001, 1001 + n))     # roll numbers
    counts = [linear_search(register, r)[1] for r in register]
    absent = linear_search(register, 9999)[1]
    print(f"n = {n}: best = {min(counts)}, worst found = "
          f"{max(counts)}, absent = {absent}")
    print(f"   average over all positions = {sum(counts) / n}"
          f"  (formula (n + 1)/2 = {(n + 1) / 2})")
    p = 0.2                        # 20% of searches: absentees
    expected = p * n + (1 - p) * (n + 1) / 2
    print(f"   expected with 20% absent targets = {expected:.1f}")
