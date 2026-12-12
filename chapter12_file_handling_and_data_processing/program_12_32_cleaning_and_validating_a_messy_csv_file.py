import csv

valid, rejected = [], []
with open("marks_raw.csv", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f, skipinitialspace=True)
    reader.fieldnames = [h.strip() for h in reader.fieldnames]
    for line_no, row in enumerate(reader, start=2):
        if not any(v and v.strip() for v in row.values()):
            continue                                  # blank line
        name = " ".join(row["name"].split()).title()  # tidy name
        text = (row["marks"] or "").strip()
        try:
            marks = int(text)
            if not 0 <= marks <= 100:
                raise ValueError("outside 0-100")
        except ValueError as e:
            reason = "missing" if not text else f"{text!r}: {e}"
            rejected.append((line_no, name, reason))
            continue
        valid.append({"roll": int(row["roll"]), "name": name,
                      "marks": marks})
for v in valid:
    print(v)
for r in rejected:
    print("rejected line", *r)
