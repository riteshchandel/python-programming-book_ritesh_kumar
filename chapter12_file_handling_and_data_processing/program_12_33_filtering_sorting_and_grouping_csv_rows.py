import csv
from collections import defaultdict
from statistics import mean

with open("students.csv", encoding="utf-8", newline="") as f:
    rows = [dict(r, marks=int(r["marks"])) for r in csv.DictReader(f)]

toppers = sorted((r for r in rows if r["branch"] == "CSE"
                  and r["marks"] >= 75),
                 key=lambda r: r["marks"], reverse=True)
print([f"{r['name']} ({r['marks']})" for r in toppers])

by_branch = defaultdict(list)
for r in rows:
    by_branch[r["branch"]].append(r["marks"])
for branch, marks in sorted(by_branch.items()):
    print(f"{branch:4}{len(marks):3} students, "
          f"mean {mean(marks):6.2f},"
          f" best {max(marks)}")
