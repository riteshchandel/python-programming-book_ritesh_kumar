def parse(record):
    name, marks = record.split(",")
    return name, int(marks)                # may raise ValueError

def load(records):
    return [parse(r) for r in records]     # does not handle it

def main():
    try:
        print(load(["Asha,88", "Ravi,7x"]))
    except ValueError as e:                # handled two levels up
        print("main: could not load data ->", e)

main()
