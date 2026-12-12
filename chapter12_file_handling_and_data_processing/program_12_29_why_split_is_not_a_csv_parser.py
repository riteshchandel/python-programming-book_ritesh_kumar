import csv

with open("addresses.csv", encoding="utf-8", newline="") as f:
    lines = f.read().splitlines()
print("split(','):", lines[1].split(","))

with open("addresses.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.reader(f))
for row in rows[1:]:
    print(len(row), "fields:", row)
