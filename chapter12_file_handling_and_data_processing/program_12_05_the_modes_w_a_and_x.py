def show(path):
    with open(path, encoding="utf-8") as f:
        print("  ", repr(f.read()))

with open("todo.txt", "w", encoding="utf-8") as f:     # create
    f.write("submit lab file\nrevise unit 3\n")
show("todo.txt")
with open("todo.txt", "w", encoding="utf-8") as f:     # truncates!
    f.write("pay exam fee\n")
show("todo.txt")
with open("todo.txt", "a", encoding="utf-8") as f:     # append
    f.write("book library slot\n")
show("todo.txt")
for attempt in (1, 2):
    try:
        with open("report_final.txt", "x", encoding="utf-8") as f:
            f.write("final report\n")
        print(f"   attempt {attempt}: created report_final.txt")
    except FileExistsError:
        print(f"   attempt {attempt}: FileExistsError, no change")
