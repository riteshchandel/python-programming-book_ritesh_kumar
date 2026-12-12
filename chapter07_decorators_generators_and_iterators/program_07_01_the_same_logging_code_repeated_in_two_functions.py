def calculate_total(values):
    print("[LOG] calculate_total started")
    result = sum(values)
    print("[LOG] calculate_total finished")
    return result

def calculate_average(values):
    print("[LOG] calculate_average started")
    result = sum(values) / len(values)
    print("[LOG] calculate_average finished")
    return result

print(calculate_total([10, 20, 30]))
print(calculate_average([10, 20, 30]))
