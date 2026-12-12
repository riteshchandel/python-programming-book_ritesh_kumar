def add_record(records):
    records.append("new record")      # changes the caller's list

def replace_list(records):
    records = ["X", "Y"]              # rebinds only the local name

data = ["A", "B"]
add_record(data)
print(data)

data = ["A", "B"]
replace_list(data)
print(data)
