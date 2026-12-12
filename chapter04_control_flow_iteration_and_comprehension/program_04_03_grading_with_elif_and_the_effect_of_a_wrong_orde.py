marks = 82

if marks >= 90:
    grade = "A+"
elif marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >= 50:
    grade = "D"
else:
    grade = "F"
print("Grade:", grade)

# The same thresholds in the WRONG order
if marks >= 50:
    wrong = "D"
elif marks >= 90:
    wrong = "A+"
else:
    wrong = "F"
print("Grade with wrong order:", wrong)
