x, y = (12, 7)
first, second, third = ["red", "green", "blue"]
a, b, c = "cat"
print(x, y, first, third, a, c)

first, *middle, last = [10, 20, 30, 40, 50]
print(first, middle, last)
head, *tail = [5, 6, 7, 8]
*initial, final = [5, 6, 7, 8]
print(head, tail, initial, final)

name, (age, department) = ("Asha", (21, "AI&DS"))
print(name, age, department)

def describe(name, age, city):
    print(f"{name} is {age} years old and lives in {city}.")

describe(*("Aman", 20, "Delhi"))
describe(**{"name": "Neha", "age": 21, "city": "Gurugram"})
