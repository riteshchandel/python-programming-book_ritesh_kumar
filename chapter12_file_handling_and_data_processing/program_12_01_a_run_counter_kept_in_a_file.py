from pathlib import Path

counter_file = Path("visits.txt")
if counter_file.exists():
    visits = int(counter_file.read_text(encoding="utf-8"))
else:
    visits = 0
visits += 1
counter_file.write_text(str(visits), encoding="utf-8")
print(f"This program has been run {visits} time(s).")
