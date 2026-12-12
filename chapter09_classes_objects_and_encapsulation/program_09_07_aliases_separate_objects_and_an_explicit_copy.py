import copy

class Box:
    def __init__(self, value):
        self.value = value

box_a = Box(10)
box_b = box_a                 # a second name, not a new object
box_b.value = 25
print(box_a.value, box_a is box_b)

box_c = Box(25)               # a new object with equal data
print(box_a is box_c, box_a == box_c)

box_d = copy.copy(box_a)      # an explicit copy
box_d.value = 99
print(box_a.value, box_d.value)
