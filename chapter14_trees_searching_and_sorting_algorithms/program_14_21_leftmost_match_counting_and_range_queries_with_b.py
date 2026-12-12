import bisect

def first_index(a, x):
    lo, hi = 0, len(a)
    while lo < hi:                     # leftmost i with a[i] >= x
        mid = (lo + hi) // 2
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo if lo < len(a) and a[lo] == x else -1

marks = [35, 42, 42, 42, 58, 67, 67, 81, 90]
print("first 42:", first_index(marks, 42),
      "| bisect_left:", bisect.bisect_left(marks, 42),
      "| bisect_right:", bisect.bisect_right(marks, 42))
print("count of 67:", bisect.bisect_right(marks, 67) -
      bisect.bisect_left(marks, 67))
print("marks from 40 to 70:",
      marks[bisect.bisect_left(marks, 40):
            bisect.bisect_right(marks, 70)])

books = [("Data Structures", 2019), ("Discrete Maths", 2021),
         ("Python Programming", 2025), ("Signals", 2018)]
i = bisect.bisect_left(books, "Python", key=lambda b: b[0])  # 3.10+
print("first title from 'Python':", books[i])
