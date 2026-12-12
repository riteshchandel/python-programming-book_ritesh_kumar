marks = [65, 82, 39, 91, 74]

print("Average   :", sum(m for m in marks) / len(marks))
print("Highest   :", max(m for m in marks))
print("Any failed:", any(m < 40 for m in marks))
print("All valid :", all(0 <= m <= 100 for m in marks))

def checked(m):
    print("  checking", m)
    return m < 40

print(any(checked(m) for m in marks))     # stops at the first True
