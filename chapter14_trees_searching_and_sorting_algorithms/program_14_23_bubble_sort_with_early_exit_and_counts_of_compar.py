def bubble_sort(a):
    a = list(a)
    comparisons = swaps = 0
    for end in range(len(a) - 1, 0, -1):
        swapped = False
        for i in range(end):              # largest bubbles to a[end]
            comparisons += 1
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swaps += 1
                swapped = True
        if not swapped:                   # no swap: already sorted
            break
    return a, comparisons, swaps

for name, data in [("random", [64, 25, 12, 22, 11, 90, 47]),
                   ("sorted", [11, 12, 22, 25, 47, 64, 90]),
                   ("reverse", [90, 64, 47, 25, 22, 12, 11])]:
    result, c, s = bubble_sort(data)
    print(f"{name:8} {result}  comparisons={c:2} swaps={s:2}")
