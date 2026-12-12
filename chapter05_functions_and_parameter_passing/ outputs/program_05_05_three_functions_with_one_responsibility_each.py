def calculate_average(marks):
    if not marks:
        raise ValueError("At least one mark is required")
    return sum(marks) / len(marks)

def classify_result(average):
    if average >= 75:
        return "Distinction"
    if average >= 40:
        return "Pass"
    return "Fail"

def display_result(name, marks):
    average = calculate_average(marks)
    category = classify_result(average)
    print(f"{name}: {average:.2f} - {category}")

display_result("Asha", [78, 82, 69])
display_result("Kabir", [35, 41, 38])

# Each small function can be tested on its own
print(calculate_average([50, 60]) == 55)
print(classify_result(75), classify_result(39.9))
