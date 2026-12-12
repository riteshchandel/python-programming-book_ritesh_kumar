def read_values(source, rejected):
    for item in source:
        try:
            yield int(item)
        except ValueError:
            rejected.append(item)         # record, then carry on

def keep_valid(values):
    for value in values:
        if value >= 0:
            yield value

def scale(values, factor):
    for value in values:
        yield value * factor

raw = ["12", "-4", "8", "abc", "15", "0", "7.5"]
rejected = []
result = scale(keep_valid(read_values(raw, rejected)), 2)
print(list(result))
print("rejected:", rejected)
