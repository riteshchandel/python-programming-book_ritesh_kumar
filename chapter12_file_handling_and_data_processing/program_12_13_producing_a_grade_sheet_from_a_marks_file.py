def grade(m):
    return "O" if m >= 90 else "A" if m >= 75 else "B" if m >= 60 \
        else "C" if m >= 40 else "F"

with open("results.txt", "w", encoding="utf-8") as f:
    f.write("101|Asha Verma|88\n102|Ravi Kumar|74\n103|Meera Iyer|91\n"
            "104|Kabir Singh|38\n")

with open("results.txt", encoding="utf-8") as src, \
     open("grades.txt", "w", encoding="utf-8") as out:
    out.write(f"{'Roll':<6}{'Name':<14}{'Marks':>5}  Grade\n")
    for line in src:
        roll, name, marks = line.rstrip("\n").split("|")
        m = int(marks)
        out.write(f"{roll:<6}{name:<14}{m:>5}  {grade(m)}\n")
with open("grades.txt", encoding="utf-8") as f:
    print(f.read(), end="")
