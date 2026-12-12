def selection_sort(a):
    a = list(a)
    comparisons = swaps = 0
    for i in range(len(a) - 1):
        smallest = i
        for j in range(i + 1, len(a)):    # find the minimum of a[i:]
            comparisons += 1
            if a[j] < a[smallest]:
                smallest = j
        if smallest != i:
            a[i], a[smallest] = a[smallest], a[i]
            swaps += 1
        print(f"   pass {i + 1}: {a}")
    return a, comparisons, swaps

result, c, s = selection_sort([29, 10, 14, 37, 13])
print("comparisons:", c, "| swaps:", s)
