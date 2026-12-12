def risky():
    try:
        raise ValueError("important problem")
    finally:
        return "everything is fine"      # discards the exception!

print(risky())
