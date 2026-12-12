def calculate_area(length, width):
    area = length * width
    return area

result = calculate_area(8, 5)
print(result)
try:
    print(area)
except NameError as e:
    print("NameError:", e)

def show_value(value):
    temporary = value * 2            # a fresh local in every call
    print("temporary =", temporary)

show_value(5)
show_value(12)
