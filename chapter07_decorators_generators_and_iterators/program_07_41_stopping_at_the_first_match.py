produced = 0

def candidates(limit):
    global produced
    for n in range(1, limit + 1):
        produced += 1
        yield n

first = next((n for n in candidates(10_000_000) if n % 97 == 0),
             None)
print("first multiple of 97:", first)
print("values actually produced:", produced)

employees = [{"name": "Asha", "dept": "AI"},
             {"name": "Kabir", "dept": "CSE"},
             {"name": "Meera", "dept": "AI"}]
print(next((e for e in employees if e["dept"] == "AI"), None))
print(next((e for e in employees if e["dept"] == "ECE"), None))
