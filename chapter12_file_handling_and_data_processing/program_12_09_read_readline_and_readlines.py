with open("notice.txt", encoding="utf-8") as f:
    first = f.readline()                 # one line, with its \n
    second = f.readline()
    rest = f.read()                      # everything that remains
    end = f.readline()                   # "" at the end of the file
print(repr(first))
print(repr(second))
print(len(rest.splitlines()), "more lines;", repr(end))

with open("notice.txt", encoding="utf-8") as f:
    lines = f.readlines()                # a list of all lines
print(len(lines), "lines; last:", repr(lines[-1]))
