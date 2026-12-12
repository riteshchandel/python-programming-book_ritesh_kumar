def selection_sort_by(a, key):
    a = list(a)
    for i in range(len(a) - 1):
        m = min(range(i, len(a)), key=lambda j: key(a[j]))
        a[i], a[m] = a[m], a[i]
    return a

# applications already in order of submission time
apps = [("Asha", "CSE"), ("Ravi", "ECE"), ("Meera", "CSE"),
        ("Kabir", "ECE"), ("Nisha", "CSE")]
branch = lambda r: r[1]
print("stable (sorted)  :", [n for n, _ in sorted(apps, key=branch)])
print("selection sort   :",
      [n for n, _ in selection_sort_by(apps, branch)])
