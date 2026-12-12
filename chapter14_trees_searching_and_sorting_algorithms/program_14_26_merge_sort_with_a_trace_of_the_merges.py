def merge(left, right):
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:          # <= keeps equal items stable
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]

def merge_sort(a, depth=0, trace=False):
    if len(a) <= 1:
        return list(a)
    mid = len(a) // 2
    left = merge_sort(a[:mid], depth + 1, trace)
    right = merge_sort(a[mid:], depth + 1, trace)
    merged = merge(left, right)
    if trace:
        print("   " * depth + f"merge {left} + {right} -> {merged}")
    return merged

print(merge_sort([38, 27, 43, 3, 9, 82, 10], trace=True))
