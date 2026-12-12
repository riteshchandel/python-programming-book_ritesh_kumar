longest, count = "", 0
with open("notice.txt", encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):   # one line at a time
        line = line.rstrip("\n")
        count += 1
        if "Students" in line:
            print(f"{number:>3}: {line}")
        if len(line) > len(longest):
            longest = line
print(count, "lines; longest has", len(longest), "characters")
