def add_bonus_in_place(marks, bonus):    # mutates its input
    for i in range(len(marks)):
        marks[i] += bonus

def add_bonus(marks, bonus):             # returns a new list
    return [mark + bonus for mark in marks]

original = [65, 72, 81]
updated = add_bonus(original, 5)
print(original, updated)

add_bonus_in_place(original, 5)
print(original)                          # the caller's list changed

point = (3, 4)                           # tuples cannot be modified
try:
    point[0] = 10
except TypeError as e:
    print("TypeError:", e)
moved = (point[0] + 1, point[1])         # build a new tuple instead
print(point, moved)
