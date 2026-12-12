def sift_down(a, start, end):
    """Restore the max-heap property for a[start:end]."""
    root = start
    while (child := 2 * root + 1) < end:
        if child + 1 < end and a[child + 1] > a[child]:
            child += 1                      # the larger child
        if a[root] >= a[child]:
            return
        a[root], a[child] = a[child], a[root]
        root = child

def heap_sort(a):
    a = list(a)
    n = len(a)
    for start in range(n // 2 - 1, -1, -1):  # build a max-heap: O(n)
        sift_down(a, start, n)
    print("   max-heap:", a)
    for end in range(n - 1, 0, -1):          # move max to the end
        a[0], a[end] = a[end], a[0]
        sift_down(a, 0, end)
    return a

print(heap_sort([12, 11, 13, 5, 6, 7, 21, 3]))
