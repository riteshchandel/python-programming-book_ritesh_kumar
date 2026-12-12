import csv
from collections import Counter

levels, errors_by_hour, messages = Counter(), Counter(), Counter()
with open("app.log", encoding="utf-8") as f:
    for line in f:
        date, time, level, message = line.rstrip("\n").split(" ", 3)
        levels[level] += 1
        if level == "ERROR":
            errors_by_hour[time[:2] + ":00"] += 1
            messages[message] += 1

print("by level:", dict(levels))
print("errors by hour:", dict(sorted(errors_by_hour.items())))
print("most frequent error:", messages.most_common(1)[0])

with open("log_report.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["level", "count"])
    w.writerows(levels.most_common())
with open("log_report.csv", encoding="utf-8") as f:
    print(f.read(), end="")
