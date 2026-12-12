def calculate_average(marks):
    """Return the arithmetic mean of a sequence of marks.

    Args:
        marks: A non-empty sequence of numeric marks.

    Returns:
        The arithmetic mean as a floating-point value.

    Raises:
        ValueError: If marks is empty.
    """
    if not marks:
        raise ValueError("At least one mark is required")
    return sum(marks) / len(marks)

print(calculate_average([70, 80, 90]))
