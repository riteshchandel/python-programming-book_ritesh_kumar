records = [(101, "Asha Verma", 88), (102, "Ravi Kumar", 74),
           (103, "Meera Iyer", 91)]
with open("results.txt", "w", encoding="utf-8") as f:
    for roll, name, marks in records:
        f.write(f"{roll}|{name}|{marks}\n")

loaded = []
with open("results.txt", encoding="utf-8") as f:
    for line in f:
        roll, name, marks = line.rstrip("\n").split("|")
        loaded.append((int(roll), name, int(marks)))   # text -> types
print(loaded == records, loaded[1])
