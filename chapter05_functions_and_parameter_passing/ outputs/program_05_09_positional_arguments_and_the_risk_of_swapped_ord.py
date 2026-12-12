def calculate_total(price, quantity):
    return price * quantity

def display_student(name, marks):
    print(f"Student: {name}, Marks: {marks}")

print(calculate_total(250, 4))
display_student("Ravi", 86)
display_student(86, "Ravi")      # accepted, but the meaning is wrong
