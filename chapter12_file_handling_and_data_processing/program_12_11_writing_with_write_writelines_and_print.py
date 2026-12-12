subjects = ["Python Programming", "Discrete Maths", "Physics"]
with open("subjects.txt", "w", encoding="utf-8") as f:
    n = f.write("Semester 2 subjects\n")   # returns length written
    f.writelines(subjects)                    # no separators added!
from pathlib import Path
print(n, repr(Path("subjects.txt").read_text(encoding="utf-8")))

with open("subjects.txt", "w", encoding="utf-8") as f:
    f.write("Semester 2 subjects\n")
    f.writelines(s + "\n" for s in subjects)
    print(f"Credits: {4 + 3 + 4}", file=f)  # print() into a file
print(Path("subjects.txt").read_text(encoding="utf-8"), end="")
try:
    with open("subjects.txt", "a", encoding="utf-8") as f:
        f.write(11)
except TypeError as e:
    print("TypeError:", e)
