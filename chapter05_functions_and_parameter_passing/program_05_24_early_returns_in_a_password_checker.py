def password_problem(pw):
    """Return None for a strong password, else the first problem."""
    if len(pw) < 8:
        return "too short (minimum 8 characters)"
    if not any(ch.isdigit() for ch in pw):
        return "needs at least one digit"
    if not any(ch.isupper() for ch in pw):
        return "needs at least one capital letter"
    if pw.lower() in {"password1", "qwerty123"}:
        return "too common"
    return None

for pw in ("abc12", "sunshine", "sunshine7", "Password1",
           "Riv3rSide"):
    problem = password_problem(pw)
    print(f"{pw:10} ->", "strong" if problem is None else problem)
