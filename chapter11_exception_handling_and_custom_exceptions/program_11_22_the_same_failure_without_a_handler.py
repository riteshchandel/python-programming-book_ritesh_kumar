def parse(record):
    name, marks = record.split(",")
    return name, int(marks)

def load(records):
    return [parse(r) for r in records]

load(["Asha,88", "Ravi,7x"])
