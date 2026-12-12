def insertion_sort(a, show=False):
    a = list(a)
    shifts = 0
    for i in range(1, len(a)):
        key, j = a[i], i - 1
        while j >= 0 and a[j] > key:      # shift larger items right
            a[j + 1] = a[j]
            j -= 1
            shifts += 1
        a[j + 1] = key
        if show:
            print(f"   insert {key:2}: {a[:i + 1]} | {a[i + 1:]}")
    return a, shifts

insertion_sort([31, 41, 59, 26, 41, 58], show=True)
for name, data in [("sorted", list(range(10))),
                   ("nearly sorted", [0, 1, 2, 4, 3, 5, 6, 8, 7, 9]),
                   ("reverse", list(range(9, -1, -1)))]:
    print(f"{name:14} shifts = {insertion_sort(data)[1]}")
