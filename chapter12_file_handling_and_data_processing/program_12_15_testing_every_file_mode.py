import os

def trial(mode, exists):
    if os.path.exists("t.txt"):
        os.remove("t.txt")
    if exists:
        with open("t.txt", "w") as f:
            f.write("ABCDE")
    try:
        with open("t.txt", mode) as f:
            start = f.tell()
            if "r" in mode and "+" not in mode:
                f.read()
            else:
                f.write("xy")
        with open("t.txt") as f:
            result = f.read()
        return f"start={start}  file now {result!r}"
    except OSError as e:
        return type(e).__name__

print(f"{'mode':5}{'existing file ABCDE':28}{'missing file'}")
for mode in ["r", "w", "a", "x", "r+", "w+", "a+"]:
    print(f"{mode:5}{trial(mode, True):28}{trial(mode, False)}")
