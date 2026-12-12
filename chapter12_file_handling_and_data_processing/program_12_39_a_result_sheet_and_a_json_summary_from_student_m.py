import csv, json
from collections import Counter, defaultdict
from statistics import mean

def grade(m):
    for g, cut in [("O", 90), ("A+", 80), ("A", 70), ("B+", 60),
                   ("B", 50), ("P", 40)]:
        if m >= cut:
            return g
    return "F"

with open("students.csv", encoding="utf-8", newline="") as f:
    rows = [dict(r, marks=int(r["marks"])) for r in csv.DictReader(f)]

with open("result_sheet.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["roll", "name", "branch",
                                      "marks", "grade"])
    w.writeheader()
    for r in sorted(rows, key=lambda r: -r["marks"]):
        w.writerow(dict(r, grade=grade(r["marks"])))

branch = defaultdict(list)
for r in rows:
    branch[r["branch"]].append(r["marks"])
summary = {"students": len(rows),
           "class_mean": round(mean(r["marks"] for r in rows), 2),
           "branch_mean": {b: round(mean(m), 2)
                           for b, m in sorted(branch.items())},
           "grades": dict(Counter(grade(r["marks"]) for r in rows))}
with open("summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)
print(json.dumps(summary))
with open("result_sheet.csv", encoding="utf-8") as f:
    print("".join(f.readlines()[:3]), end="")
