def classify_score(score):
    if score >= 80:
        return "Excellent"
    elif score >= 60:
        return "Good"
    return "Needs improvement"

def is_even(number):
    return number % 2 == 0

def get_student():
    return {"name": "Asha", "programme": "B.Tech AI&DS"}

def stop_processing():
    print("Processing stopped")
    return                              # bare return gives None

for value in (classify_score(86), is_even(14), get_student(),
              stop_processing()):
    print(type(value).__name__, "->", value)
