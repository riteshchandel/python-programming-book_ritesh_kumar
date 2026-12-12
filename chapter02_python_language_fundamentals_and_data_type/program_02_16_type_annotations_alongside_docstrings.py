def convert_to_celsius(fahrenheit: float) -> float:
    """Convert a temperature from Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9

def find_student(student_id: int) -> str | None:
    """Return a student's name, or None when no match exists."""
    records = {101: "Asha", 102: "Kabir"}
    return records.get(student_id)

print(convert_to_celsius(98.6))
print(find_student(102), find_student(999))
print(convert_to_celsius.__annotations__)
