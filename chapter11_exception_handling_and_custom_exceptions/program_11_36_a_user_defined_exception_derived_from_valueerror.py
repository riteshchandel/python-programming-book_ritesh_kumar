class InvalidAgeError(ValueError):
    """Raised when an age is outside the permitted range."""

def register_voter(name, age):
    if not 18 <= age <= 120:
        raise InvalidAgeError(f"{name}: age {age} not in 18-120")
    return f"{name} registered"

for name, age in [("Asha", 19), ("Kabir", 16)]:
    try:
        print(register_voter(name, age))
    except InvalidAgeError as e:
        print("InvalidAgeError:", e)

try:
    register_voter("Ravi", 150)
except ValueError as e:                    # old code still works
    print("caught as ValueError:", type(e).__name__)
