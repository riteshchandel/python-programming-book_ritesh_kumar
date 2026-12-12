def check_percentage(value):
    """Return value if it is a valid percentage, else raise."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"percentage must be a number, "
                        f"not {type(value).__name__}")
    if not 0 <= value <= 100:
        raise ValueError(f"percentage must be 0-100, got {value}")
    return value

for v in [82.5, 0, 100, -3, 140, "90", True]:
    try:
        print(f"{v!r:6} ok:", check_percentage(v))
    except (TypeError, ValueError) as e:
        print(f"{v!r:6} {type(e).__name__}: {e}")
