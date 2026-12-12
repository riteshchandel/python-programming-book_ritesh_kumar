def save_marks(marks):
    try:
        if any(m < 0 for m in marks):
            raise ValueError("negative mark in list")
        print("saved", marks)
    except ValueError:
        print("  save_marks: logging the failure, then re-raising")
        raise                           # same exception, unchanged

try:
    save_marks([78, -5, 90])
except ValueError as e:
    print("caller handles:", e)
