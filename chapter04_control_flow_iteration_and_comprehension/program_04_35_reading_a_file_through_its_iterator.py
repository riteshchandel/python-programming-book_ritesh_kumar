"""Read a CSV file one line at a time, skipping the header."""

with open("attendance.csv", "w", encoding="utf-8") as f:
    f.write("roll_no,name,present\n")
    for roll in range(1, 6):
        f.write(f"{roll},Student{roll},{roll % 3 != 0}\n")

with open("attendance.csv", encoding="utf-8") as file:
    header = next(file)                   # consume the first line
    print("Header :", header.strip())
    absent = 0
    for line in file:                     # continues after the header
        roll, name, present = line.strip().split(",")
        if present == "False":
            absent += 1
print("Absent :", absent)
