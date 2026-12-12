def read(path):
    try:
        open(path)
    except OSError:                       # general first: wrong order
        return "some OS problem"
    except FileNotFoundError:             # never reached
        return "file not found"

def read_fixed(path):
    try:
        open(path)
    except FileNotFoundError:             # specific first
        return "file not found"
    except OSError as e:
        return f"other OS problem: {type(e).__name__}"

print(read("missing.txt"))
print(read_fixed("missing.txt"))
print(read_fixed("/"))                    # a folder, not a file
