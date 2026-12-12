def validate(form):
    problems = []
    if not form.get("name"):
        problems.append(ValueError("name is required"))
    if not str(form.get("age", "")).isdigit():
        problems.append(TypeError("age must be a whole number"))
    if "@" not in form.get("email", ""):
        problems.append(ValueError("email is invalid"))
    if problems:
        raise ExceptionGroup("form has errors", problems)

try:
    validate({"name": "", "age": "twenty",
              "email": "asha.example.com"})
except* ValueError as group:
    for e in group.exceptions:
        print("value problem:", e)
except* TypeError as group:
    for e in group.exceptions:
        print("type problem: ", e)
