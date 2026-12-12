students = [
    ("Asha", 86, 91, 88),
    ("Rohan", 78, 82, 80),
    ("Meera", 93, 89, 95),
]

print(f"{'Name':<12}{'Total':>8}{'Average':>12}")
print("-" * 32)
for name, m1, m2, m3 in students:
    total = m1 + m2 + m3
    average = total / 3
    print(f"{name:<12}{total:>8}{average:>12.2f}")
