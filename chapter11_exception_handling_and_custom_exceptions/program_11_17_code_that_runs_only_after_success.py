def load_marks(text):
    try:
        marks = [int(t) for t in text.split(",")]
    except ValueError as e:
        print("  rejected:", e)
    else:                               # only if no exception occurred
        print("  loaded", len(marks), "marks, average",
              round(sum(marks) / len(marks), 1))

for text in ["78,85,91", "78,8S,91"]:
    print(repr(text))
    load_marks(text)
