import csv

def grade(m):
    return "O" if m >= 90 else "A" if m >= 75 else "B" if m >= 60 \
        else "C" if m >= 40 else "F"

with open("students.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
print(rows[0])
average = sum(int(r["marks"]) for r in rows) / len(rows)
print(f"class average: {average:.2f}")

with open("grades.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["roll", "name", "marks",
                                      "grade"])
    w.writeheader()
    for r in rows:
        w.writerow({"roll": r["roll"], "name": r["name"],
                    "marks": r["marks"],
                    "grade": grade(int(r["marks"]))})
with open("grades.csv", encoding="utf-8", newline="") as f:
    print("".join(f.readlines()[:4]), end="")
