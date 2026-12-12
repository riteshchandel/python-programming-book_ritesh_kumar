def read_marks():
    while True:
        text = input("Enter marks (0-100): ")
        try:
            marks = float(text)
        except ValueError:
            print(f"  '{text}' is not a number; try again")
            continue
        if 0 <= marks <= 100:
            return marks
        print(f"  {marks} is outside 0-100; try again")

m = read_marks()
print("Accepted:", m)
