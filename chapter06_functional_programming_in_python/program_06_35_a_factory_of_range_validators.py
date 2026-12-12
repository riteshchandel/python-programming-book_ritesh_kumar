def make_range_validator(field, minimum, maximum):
    def check(value):
        if minimum <= value <= maximum:
            return None
        return f"{field} must be between {minimum} and {maximum}"
    return check

rules = {"age": make_range_validator("age", 18, 60),
         "marks": make_range_validator("marks", 0, 100),
         "rating": make_range_validator("rating", 1, 5)}

form = {"age": 17, "marks": 88, "rating": 6}
for field, value in form.items():
    problem = rules[field](value)
    print(f"{field:6} = {value:<3}", problem or "ok")
