rows = ["Asha,88", "Ravi,7x", "Meera,91"]

def parse_all(rows):
    result = []
    for number, row in enumerate(rows, start=1):
        try:
            name, marks = row.split(",")
            result.append((name, int(marks)))
        except ValueError as e:
            e.add_note(f"while reading row {number}: {row!r}")
            raise
    return result

try:
    parse_all(rows)
except ValueError as e:
    print(e)
    print(e.__notes__)
