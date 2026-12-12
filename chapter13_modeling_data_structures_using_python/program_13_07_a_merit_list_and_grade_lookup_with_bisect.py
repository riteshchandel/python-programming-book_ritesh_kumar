import bisect

ranked = []                               # kept sorted at all times
for name, marks in [("Asha", 88), ("Ravi", 74), ("Meera", 91),
                    ("Kabir", 58), ("Nisha", 82), ("Arjun", 74)]:
    bisect.insort(ranked, (-marks, name))  # O(log n) search + insert
print([f"{n}:{-m}" for m, n in ranked])

def grade(m, cuts=(40, 50, 60, 70, 80, 90),
          letters=("F", "P", "B", "B+", "A", "A+", "O")):
    return letters[bisect.bisect_right(cuts, m)]

print([(m, grade(m)) for m in (39, 40, 69, 70, 90, 100)])
k = bisect.bisect_right(ranked, (-80, chr(0x10FFFF)))
print("students with 80 or more:", k, [n for _, n in ranked[:k]])
