total = 0.0
count = 0

while True:
    value = input("Enter marks (-1 to finish): ")
    try:
        marks_value = float(value)
    except ValueError:
        print("Enter a numeric value.")
        continue
    if marks_value == -1:
        break
    if not 0 <= marks_value <= 100:
        print("Marks must be between 0 and 100.")
        continue
    total += marks_value
    count += 1

if count > 0:
    print(f"Average of {count} marks: {total / count:.2f}")
else:
    print("No valid marks were entered.")
