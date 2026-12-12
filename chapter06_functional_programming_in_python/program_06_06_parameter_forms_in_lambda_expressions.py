power = lambda number, exponent=2: number ** exponent
total = lambda *values: sum(values)
label = lambda name, *, dept: f"{name} - {dept}"
options = lambda **opts: opts

print(power(5), power(5, 3))
print(total(2, 4, 6, 8), total())
print(label("Asha", dept="AI&DS"))
print(options(theme="light", level=2))
try:
    label("Asha", "AI&DS")
except TypeError as e:
    print("TypeError:", e)
