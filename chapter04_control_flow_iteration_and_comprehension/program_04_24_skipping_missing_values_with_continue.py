marks = [78, None, 91, 65, None, 84]
valid_total = 0
valid_count = 0

for score in marks:
    if score is None:            # missing value: skip it
        continue
    valid_total += score
    valid_count += 1

if valid_count:
    print("Valid:", valid_count, "Average:", valid_total / valid_count)
else:
    print("No valid marks are available.")
