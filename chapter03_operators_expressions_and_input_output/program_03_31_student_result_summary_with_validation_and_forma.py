name = input("Enter student name: ").strip()

marks = []
for subject_no in range(1, 4):
    while True:
        text = input(f"Enter marks for subject {subject_no} (0-100): ")
        try:
            value = float(text)
            if 0 <= value <= 100:
                marks.append(value)
                break
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Enter a valid number.")

total = sum(marks)
average = total / len(marks)

print("\nSTUDENT RESULT")
print("-" * 30)
print(f"Name   : {name}")
print(f"Total  : {total:.2f}")
print(f"Average: {average:.2f}")
