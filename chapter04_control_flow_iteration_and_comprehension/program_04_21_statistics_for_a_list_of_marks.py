marks = [78, 45, 91, 33, 67, 84]

total = 0
pass_count = 0
for score in marks:
    total += score
    if score >= 40:
        pass_count += 1

if len(marks) > 0:
    average = total / len(marks)
    print(f"Number of students: {len(marks)}")
    print(f"Class average     : {average:.2f}")
    print(f"Students passed   : {pass_count}")
else:
    print("No marks are available.")
