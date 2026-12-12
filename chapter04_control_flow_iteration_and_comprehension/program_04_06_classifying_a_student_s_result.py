try:
    marks = float(input("Enter marks (0-100): "))
    if not 0 <= marks <= 100:
        print("Error: marks must be between 0 and 100.")
    elif marks >= 90:
        print("Grade: A+")
    elif marks >= 80:
        print("Grade: A")
    elif marks >= 70:
        print("Grade: B")
    elif marks >= 60:
        print("Grade: C")
    elif marks >= 50:
        print("Grade: D")
    elif marks >= 40:
        print("Grade: E")
    else:
        print("Result: Fail")
except ValueError:
    print("Error: enter a valid numeric value.")
