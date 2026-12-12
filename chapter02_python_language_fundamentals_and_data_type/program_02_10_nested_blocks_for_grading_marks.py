marks = [72, 85, 39, 91, 48]

for mark in marks:
    if mark >= 40:
        if mark >= 75:
            print(mark, "Distinction")
        else:
            print(mark, "Pass")
    else:
        print(mark, "Fail")
