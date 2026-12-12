raw = ["78", "85", "absent", "", "112", "91", "8O", "64"]
valid, rejected = [], []

for position, text in enumerate(raw, start=1):
    try:
        mark = int(text)
        if not 0 <= mark <= 100:
            raise ValueError(f"{mark} outside 0-100")
    except ValueError as e:
        rejected.append((position, text, str(e)))
        continue                          # skip this entry only
    valid.append(mark)

print("valid:", valid, "average", round(sum(valid) / len(valid), 2))
for pos, text, why in rejected:
    print(f"  row {pos}: {text!r:9} {why}")
