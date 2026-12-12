def classify_result(marks):
    """Return a result category based on the average marks."""
    if not marks:
        raise ValueError("At least one mark is required")

    average = sum(marks) / len(marks)

    if average >= 75:
        return "Distinction"
    elif average >= 40:
        return "Pass"
    else:
        return "Fail"


# Input data for a sample student
student_marks = [78, 84, 69, 91]

# Calculate and display the classification
result = classify_result(student_marks)
print("Result:", result)
