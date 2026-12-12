def to_float(value):
    try:
        return float(value)
    except (TypeError, ValueError) as e:     # one response for both
        print(f"  cannot convert {value!r}: {type(e).__name__}")
        return None

print([to_float(v) for v in ["3.5", "3,5", None, [3]]])
